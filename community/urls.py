from django.urls import path
from . import views
urlpatterns=[path("",views.index,name="community"),path("<int:pk>/",views.detail,name="discussion_detail")]
