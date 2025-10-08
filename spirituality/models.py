from django.db import models
from django.urls import reverse
from django.utils.text import slugify

class Topic(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    image = models.ImageField(upload_to='topics/', blank=True, null=True)
    is_active = models.BooleanField(default=True, help_text='Designates whether this topic should be treated as active.')
    meta_title = models.CharField(max_length=100, blank=True, help_text='SEO title tag')
    meta_description = models.TextField(blank=True, help_text='SEO meta description')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['title']
        verbose_name = 'Topic'
        verbose_name_plural = 'Topics'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('spirituality:topic_detail', kwargs={'slug': self.slug})
        
    def get_related_topics(self, limit=3):
        """Get related topics based on shared subtopics"""
        from django.db.models import Count
        return Topic.objects.filter(
            subtopics__in=self.subtopics.all()
        ).exclude(
            id=self.id
        ).annotate(
            num_subtopics=Count('subtopics')
        ).order_by('-num_subtopics')[:limit]

class Subtopic(models.Model):
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='subtopics')
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    image = models.ImageField(upload_to='subtopics/', blank=True, null=True)
    is_active = models.BooleanField(default=True, help_text='Designates whether this subtopic should be treated as active.')
    meta_title = models.CharField(max_length=100, blank=True, help_text='SEO title tag')
    meta_description = models.TextField(blank=True, help_text='SEO meta description')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['topic__title', 'title']
        unique_together = ('topic', 'slug')
        verbose_name = 'Subtopic'
        verbose_name_plural = 'Subtopics'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = f"{self.topic.slug}-{slugify(self.title)}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.topic.title} - {self.title}"

    def get_absolute_url(self):
        return reverse('subtopic_detail', kwargs={
            'topic_slug': self.topic.slug,
            'subtopic_slug': self.slug
        })

class Content(models.Model):
    subtopic = models.ForeignKey(Subtopic, on_delete=models.CASCADE, related_name='contents')
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    content = models.TextField()
    image = models.ImageField(upload_to='contents/', blank=True, null=True)
    is_featured = models.BooleanField(default=False, help_text='Designates whether this content should be featured on the home page.')
    is_active = models.BooleanField(default=True, help_text='Designates whether this content should be treated as active.')
    meta_title = models.CharField(max_length=100, blank=True, help_text='SEO title tag')
    meta_description = models.TextField(blank=True, help_text='SEO meta description')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-is_featured', '-created_at']
        verbose_name = 'Content'
        verbose_name_plural = 'Contents'

    def __str__(self):
        return f"{self.subtopic.topic.title} - {self.subtopic.title} - {self.title}"
        
    def get_related_content(self, limit=2):
        """Get related content from the same subtopic"""
        return Content.objects.filter(
            subtopic=self.subtopic
        ).exclude(
            id=self.id
        ).order_by('-is_featured', '-created_at')[:limit]
