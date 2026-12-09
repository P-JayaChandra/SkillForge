from django.urls import path
from . import views
urlpatterns=[path("",views.index,name="challenges"),path("<slug:slug>/",views.detail,name="challenge_detail")]
