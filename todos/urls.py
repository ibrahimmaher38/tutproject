from django.urls import path
from . import views

urlpatterns = [
    path('hello/', views.hello_world_view, name='hello_world'),
    path('hello-python/', views.hello_python_view, name='hello_python'),
    path('hello-html/', views.hello_html_view, name='hello_html')
]