from hspapp import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register('form-creation', views.PatientViewSet, basename = "creation")
router.register('appointment', views.AppointmentViewSet, basename = "appoint")
router.register('dashboard', views.DashboardViewSet, basename = "dashboard")

urlpatterns = [
     
]

urlpatterns = router.urls