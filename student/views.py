from django.db.models import Count
from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator

from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.decorators import action
from rest_framework.response import Response

from django.shortcuts import render, get_object_or_404
from django.db.models import Count
from .models import Course, Enrollment


from .models import Course, Enrollment
from .serializers import (
    CourseSerializer,
    CourseSummarySerializer,
    EnrollmentSerializer
)
from .permissions import IsOwnerOrStaff, IsEnrollmentOwner
from .filters import CourseFilter


class CourseViewSet(ModelViewSet):
    queryset = Course.objects.select_related('owner').annotate(
        enrollments_count=Count('enrollments')
    )
    serializer_class = CourseSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filterset_class = CourseFilter
    search_fields = ('title', 'description')
    ordering_fields = ('created_at',)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def get_permissions(self):
        if self.action in ('update', 'partial_update', 'destroy'):
            return [IsOwnerOrStaff()]
        return super().get_permissions()

    @method_decorator(cache_page(60))
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @action(detail=False, methods=['get'])
    def popular(self, request):
        qs = self.get_queryset().order_by('-enrollments_count')[:5]
        serializer = self.get_serializer(qs, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def summary(self, request, pk=None):
        course = self.get_object()
        serializer = CourseSummarySerializer(course)
        return Response(serializer.data)

from django.shortcuts import get_object_or_404

class EnrollmentViewSet(ModelViewSet):
    serializer_class = EnrollmentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        course_id = self.kwargs['course_pk']
        get_object_or_404(Course, pk=course_id)
        return Enrollment.objects.filter(course_id=course_id)

    def perform_create(self, serializer):
        course = get_object_or_404(Course, pk=self.kwargs['course_pk'])
        serializer.save(
            student=self.request.user,
            course=course
        )

    def get_permissions(self):
        if self.action in ('update', 'partial_update', 'destroy'):
            return [IsEnrollmentOwner()]
        return super().get_permissions()

    

def base_view(request):
    return render(request, 'base.html')

def course_list_view(request):
    courses = Course.objects.all()
    return render(request, 'course_list.html', {'courses': courses})


def course_detail_view(request, pk):
    course = get_object_or_404(
        Course.objects.annotate(
            enrollments_count=Count('enrollments')
        ),
        pk=pk
    )
    return render(request, 'course_detail.html', {
        'course': course
    })


def enrollment_list_view(request, pk):
    enrollments = Enrollment.objects.filter(course_id=pk)
    return render(request, 'enrollments_list.html', {
        'enrollments': enrollments
    })