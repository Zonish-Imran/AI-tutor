from django import forms
from .models import ChatMessage, Course, Material


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ("title", "slug", "description")
        widgets = {"description": forms.Textarea(attrs={"rows": 5})}


class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = ("title", "content")
        widgets = {"content": forms.Textarea(attrs={"rows": 10})}


class ChatForm(forms.ModelForm):
    class Meta:
        model = ChatMessage
        fields = ("content",)
        widgets = {
            "content": forms.Textarea(attrs={
                "rows": 3,
                "placeholder": "Ask a question about this course...",
                "autofocus": True,
            })
        }
