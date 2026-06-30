from django.urls import path
from . import views

urlpatterns = [
    path('', views.entry_list, name='entry-list'),
    path('create/', views.create_entry, name='create-entry'),
    path('delete/<int:pk>/', views.delete_entry, name='delete-entry'),
    path('filter/', views.filter_entries, name='filter-entries'),
]