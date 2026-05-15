from django.urls import path
from . import views

urlpatterns = [
    path('', views.homeView, name='home'),
    path('login/', views.loginView, name='login'),
    path('register/', views.registerView, name='register'),
    path('logout/', views.logoutView, name='logout'),
    path('notes/<int:note_id>/', views.noteDetailView, name='note_detail'),
    path('notes/create/', views.createNoteView, name='create_note'),
    path('search/', views.searchView, name='search'),
]
