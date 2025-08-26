from .views import NotebookListApiView,NotebookDetailAPiVIew,NotebookCreateApiView,NotebookUpdateApiView,NotebookDeleteApiView,NotebookMixedApiView
from django.urls import path

urlpatterns = [
    path('notelar/', NotebookListApiView.as_view()),
    path('note/<int:pk>/', NotebookDetailAPiVIew.as_view()),
    path('note/create/', NotebookCreateApiView.as_view()),
    path('note/update/<int:pk>/', NotebookUpdateApiView.as_view()),
    path('note/delete/<int:pk>/', NotebookDeleteApiView.as_view()),
    path('note/mixed/<int:pk>/', NotebookMixedApiView.as_view())
]
