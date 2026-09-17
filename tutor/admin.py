from django.contrib import admin
from .models import ChatMessage, ChatSession, Course, Material


class MaterialInline(admin.TabularInline):
    model = Material
    extra = 1


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "instructor", "created_at")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [MaterialInline]


admin.site.register(ChatSession)
admin.site.register(ChatMessage)
