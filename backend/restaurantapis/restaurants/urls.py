from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from . import views

r= DefaultRouter()
r.register('categories', views.CategoryView, basename='categories')
r.register('dishs', views.DishView, basename='dishs')
urlpatterns = [
    path("", include(r.urls)),
]
