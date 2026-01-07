from rest_framework.routers import DefaultRouter
from rest_framework_nested.routers import NestedDefaultRouter
from .views import CourseViewSet, EnrollmentViewSet

router = DefaultRouter()
router.register('courses', CourseViewSet, basename='courses')

courses_router = NestedDefaultRouter(router, 'courses', lookup='course')
courses_router.register(
    'enrollments',
    EnrollmentViewSet,
    basename='course-enrollments'
)

urlpatterns = router.urls + courses_router.urls
