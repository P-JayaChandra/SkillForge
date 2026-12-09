from django.urls import path
from . import views
urlpatterns=[path("",views.index,name="courses"),path("<slug:slug>/",views.detail,name="course_detail"),path("<slug:slug>/enroll/",views.enroll,name="course_enroll")]
