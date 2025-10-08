from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.db.models import Q
from .models import Topic, Subtopic, Content

class TopicListView(ListView):
    model = Topic
    template_name = 'spirituality/topic_list.html'
    context_object_name = 'topics'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) | 
                Q(description__icontains=query)
            )
        return queryset.order_by('-created_at')

class TopicDetailView(DetailView):
    model = Topic
    template_name = 'spirituality/topic_detail.html'
    context_object_name = 'topic'
    slug_url_kwarg = 'slug'
    slug_field = 'slug'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['topic'] = self.object
        context['subtopics'] = self.object.subtopics.all().order_by('title')
        context['related_topics'] = self.object.get_related_topics()
        return context

class SubtopicDetailView(DetailView):
    model = Subtopic
    template_name = 'spirituality/subtopic_detail.html'
    context_object_name = 'subtopic'
    slug_url_kwarg = 'subtopic_slug'
    slug_field = 'slug'

    def get_object(self, queryset=None):
        if queryset is None:
            queryset = self.get_queryset()
        
        topic_slug = self.kwargs.get('topic_slug')
        subtopic_slug = self.kwargs.get('subtopic_slug')
        
        queryset = queryset.filter(
            topic__slug=topic_slug,
            slug=subtopic_slug
        )
        
        try:
            obj = queryset.get()
        except queryset.model.DoesNotExist:
            raise Http404("No %(verbose_name)s found matching the query" % {'verbose_name': queryset.model._meta.verbose_name})
        return obj

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        subtopic = self.get_object()
        subtopics = list(subtopic.topic.subtopics.all().order_by('title'))
        
        # Add navigation between subtopics
        current_index = None
        for i, st in enumerate(subtopics):
            if st.id == subtopic.id:
                current_index = i
                break
                
        if current_index is not None:
            context['prev_subtopic'] = subtopics[current_index - 1] if current_index > 0 else None
            context['next_subtopic'] = subtopics[current_index + 1] if current_index < len(subtopics) - 1 else None
        
        # Add topic and subtopics to context for the sidebar
        context['topic'] = subtopic.topic
        context['subtopics'] = subtopics
        
        return context

class ContentDetailView(DetailView):
    model = Content
    template_name = 'spirituality/content_detail.html'
    context_object_name = 'content'
    pk_url_kwarg = 'pk'

    def get_object(self, queryset=None):
        return get_object_or_404(
            Content.objects.select_related('subtopic', 'subtopic__topic'),
            pk=self.kwargs.get('pk'),
            subtopic__slug=self.kwargs.get('subtopic_slug'),
            subtopic__topic__slug=self.kwargs.get('topic_slug')
        )
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        content = self.get_object()
        
        # Get all contents in the same subtopic for navigation
        contents = list(content.subtopic.contents.all().order_by('title'))
        current_index = None
        
        for i, item in enumerate(contents):
            if item.id == content.id:
                current_index = i
                break
                
        if current_index is not None:
            context['prev_content'] = contents[current_index - 1] if current_index > 0 else None
            context['next_content'] = contents[current_index + 1] if current_index < len(contents) - 1 else None
        
        # Add related content
        context['related_contents'] = content.get_related_content()
        
        return context

# Admin Views (Protected with LoginRequiredMixin)
class TopicCreateView(LoginRequiredMixin, CreateView):
    model = Topic
    template_name = 'spirituality/topic_form.html'
    fields = ['title', 'description', 'image']
    success_url = reverse_lazy('topic_list')

    def form_valid(self, form):
        messages.success(self.request, 'Topic created successfully!')
        return super().form_valid(form)

class TopicUpdateView(LoginRequiredMixin, UpdateView):
    model = Topic
    template_name = 'spirituality/topic_form.html'
    fields = ['title', 'description', 'image']
    slug_url_kwarg = 'slug'
    slug_field = 'slug'

    def get_success_url(self):
        return reverse_lazy('topic_detail', kwargs={'slug': self.object.slug})

    def form_valid(self, form):
        messages.success(self.request, 'Topic updated successfully!')
        return super().form_valid(form)

def home(request):
    featured_contents = Content.objects.filter(is_featured=True).order_by('-created_at')[:3]
    recent_topics = Topic.objects.all().order_by('-created_at')[:5]
    
    context = {
        'featured_contents': featured_contents,
        'recent_topics': recent_topics,
    }
    return render(request, 'spirituality/home.html', context)
