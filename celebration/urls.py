from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_view, name='landing'),
    path('celebrate/', views.celebration_view, name='celebration'),
    path('love-note/', views.love_note_view, name='love_note'),
    path('memories/', views.memories_view, name='memories'),
    path('memories/delete/<int:pk>/', views.delete_memory_view, name='delete_memory'),
    path('switch-role/', views.switch_role_view, name='switch_role'),
    path('upload-audio/', views.upload_audio_view, name='upload_audio'),
    path('reset/', views.reset_session_view, name='reset_session'),
]
