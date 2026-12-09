from django.urls import path
from . import views
urlpatterns=[path("",views.index,name="assessments"),path("<int:pk>/take/",views.take,name="take_assessment")]
