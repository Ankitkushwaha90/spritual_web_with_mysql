from django.urls import path
from . import views

app_name = 'spirituality'

urlpatterns = [
    # Topic URLs
    path('', views.TopicListView.as_view(), name='topic_list'),
    path('create/', views.TopicCreateView.as_view(), name='topic_create'),
    path('<slug:slug>/', views.TopicDetailView.as_view(), name='topic_detail'),
    path('<slug:slug>/update/', views.TopicUpdateView.as_view(), name='topic_update'),
    
    # Subtopic URLs
    path('<slug:topic_slug>/<slug:subtopic_slug>/', 
         views.SubtopicDetailView.as_view(), name='subtopic_detail'),
    
    # Content URLs
    path('<slug:topic_slug>/<slug:subtopic_slug>/<int:pk>/', 
         views.ContentDetailView.as_view(), name='content_detail'),
]
