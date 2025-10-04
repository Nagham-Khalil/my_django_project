from django.urls import path
from . import views
urlpatterns=[
    path('',views.home),
    path('posts',views.post_list,name='post_list'),
    path('contact',views.contact_view,)
]