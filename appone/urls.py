from appone import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register('dropdown', views.DropdownViewSet, basename = "dropdown")
router.register('ListViewSet', views.ListViewSet, basename= 'list')
router.register('master', views.MasterViewSet, basename= 'master')


urlpatterns = [
     
]

urlpatterns = router.urls