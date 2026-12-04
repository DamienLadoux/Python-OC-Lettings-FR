"""Define the namespaced URL routes for the lettings application."""

from django.urls import path

from . import views


app_name = 'lettings'

urlpatterns = [
    path('', views.index, name='index'),
    path('<int:letting_id>/', views.letting, name='letting'),
]
