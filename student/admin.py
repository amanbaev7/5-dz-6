from django.contrib import admin
from .models import Course, Enrollment

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):    
    list_display = ('title', 'level', 'owner', 'created_at')
    search_fields = ('title', 'description', 'level', 'owner__username')
    list_filter = ('level', 'created_at')
    ordering = ('-created_at',)
@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('course', 'student', 'status', 'created_at')
    search_fields = ('course__title', 'student__username', 'status')
    list_filter = ('status', 'created_at')
    ordering = ('-created_at',)
    raw_id_fields = ('course', 'student')
    date_hierarchy = 'created_at'