from django.urls import path
from . import views
urlpatterns=[path("",views.index,name="playground"),path("<int:pk>/delete/",views.delete,name="snippet_delete")]
