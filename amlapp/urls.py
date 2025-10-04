from . import views
from django.urls import path

urlpatterns = [
    path('',views.demo, name='index'),
    path('schedule/',views.schedule,name='schedule'),
    path('about/',views.about,name='about'),
    path('blogsingle/',views.blogsingle,name='blogsingle'),
    path('blog/',views.blog,name='blog'),
    path('contact/',views.contact,name='contact'),
    path('gallery/',views.gallery,name='gallery'),
    path('main/',views.main,name='main'),
    path('cricket/',views.cricket,name='cricket'),
   
    





]
