from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ChatForm, CourseForm, MaterialForm
from .models import ChatMessage, ChatSession, Course
from .services import answer_question


def home(request):
    courses = Course.objects.select_related("instructor")[:6]
    return render(request, "tutor/home.html", {"courses": courses})


@login_required
def dashboard(request):
    courses = Course.objects.filter(Q(students=request.user) | Q(instructor=request.user)).distinct()
    sessions = ChatSession.objects.filter(student=request.user).select_related("course")[:5]
    return render(request, "tutor/dashboard.html", {"courses": courses, "sessions": sessions})


def course_detail(request, slug):
    course = get_object_or_404(Course.objects.prefetch_related("materials"), slug=slug)
    return render(request, "tutor/course_detail.html", {"course": course})


@login_required
def enroll(request, slug):
    course = get_object_or_404(Course, slug=slug)
    course.students.add(request.user)
    messages.success(request, f"You are enrolled in {course.title}.")
    return redirect("course-detail", slug=slug)


@login_required
def course_create(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save(commit=False)
            course.instructor = request.user
            course.save()
            messages.success(request, "Course created.")
            return redirect(course)
    else:
        form = CourseForm()
    return render(request, "tutor/form.html", {"form": form, "title": "Create a course"})


@login_required
def material_create(request, slug):
    course = get_object_or_404(Course, slug=slug, instructor=request.user)
    if request.method == "POST":
        form = MaterialForm(request.POST)
        if form.is_valid():
            material = form.save(commit=False)
            material.course = course
            material.save()
            return redirect(course)
    else:
        form = MaterialForm()
    return render(request, "tutor/form.html", {"form": form, "title": f"Add material to {course.title}"})


@login_required
def chat(request, session_id=None):
    session = None
    if session_id:
        session = get_object_or_404(ChatSession, id=session_id, student=request.user)
    if request.method == "POST":
        form = ChatForm(request.POST)
        if form.is_valid():
            if session is None:
                session = ChatSession.objects.create(student=request.user)
            question = form.cleaned_data["content"]
            ChatMessage.objects.create(session=session, role="user", content=question)
            context = "\n\n".join(session.course.materials.values_list("content", flat=True)) if session.course_id else ""
            try:
                response = answer_question(question, context)
            except Exception:
                messages.error(request, "The AI provider could not be reached. Please try again.")
                return redirect("chat-session", session_id=session.id)
            ChatMessage.objects.create(session=session, role="assistant", content=response)
            if session.title == "New conversation":
                session.title = question[:150]
                session.save(update_fields=["title", "updated_at"])
            return redirect("chat-session", session_id=session.id)
    else:
        form = ChatForm()
    sessions = ChatSession.objects.filter(student=request.user)[:10]
    return render(request, "tutor/chat.html", {"session": session, "form": form, "sessions": sessions})
