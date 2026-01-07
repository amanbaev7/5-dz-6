from rest_framework import serializers
from .models import Course, Enrollment


class CourseSerializer(serializers.ModelSerializer):
    enrollments_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Course
        fields = '__all__'
        read_only_fields = ('owner', 'created_at')


class CourseSummarySerializer(serializers.ModelSerializer):
    enrollments_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Course
        fields = ('id', 'title', 'level', 'enrollments_count')


class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = '__all__'
        read_only_fields = ('student', 'course', 'created_at')

    def validate(self, attrs):
        request = self.context['request']
        course = self.context['course']

        if Enrollment.objects.filter(course=course, student=request.user).exists():
            raise serializers.ValidationError('User already enrolled in this course')

        return attrs
