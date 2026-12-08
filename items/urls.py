from django.urls import path

from . import views 

app_name = 'items'

urlpatterns = [
    path('', views.items, name='items'),
    path('<int:pk>/', views.detail, name='detail'),
    path('new/', views.new_item, name='new_item'),
    path('delete/<int:pk>/', views.delete_item, name='delete_item'),
    path('edit/<int:pk>/', views.edit_item, name='edit_item'),
]