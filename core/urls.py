from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('create/', views.create, name='create'),
    path('kino/<int:kino_id>', views.kino, name='kino'),
    path('delete/<int:kino_id>', views.delete, name='delete'),
    path('update/<int:id>', views.update, name='update'),


] 