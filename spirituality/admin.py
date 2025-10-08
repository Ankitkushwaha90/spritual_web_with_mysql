from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import Topic, Subtopic, Content

class SubtopicInline(admin.StackedInline):
    model = Subtopic
    extra = 1
    fields = ('title', 'slug', 'description', 'image', 'is_active')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('created_at', 'updated_at')
    show_change_link = True

class ContentInline(admin.StackedInline):
    model = Content
    extra = 1
    fields = ('title', 'slug', 'content', 'image', 'is_featured', 'is_active')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('created_at', 'updated_at')

@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'subtopic_count', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('created_at', 'updated_at', 'subtopic_count_display')
    fieldsets = (
        (None, {
            'fields': ('title', 'slug', 'description', 'image', 'is_active')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at', 'subtopic_count_display'),
            'classes': ('collapse',)
        }),
    )
    inlines = [SubtopicInline]
    
    def subtopic_count(self, obj):
        return obj.subtopics.count()
    subtopic_count.short_description = 'Subtopics'
    
    def subtopic_count_display(self, obj):
        count = obj.subtopics.count()
        url = (reverse('admin:spirituality_subtopic_changelist')
               + f'?topic__id__exact={obj.id}')
        return format_html('<a href="{}">{} Subtopics</a>', url, count)
    subtopic_count_display.short_description = 'Subtopics'

@admin.register(Subtopic)
class SubtopicAdmin(admin.ModelAdmin):
    list_display = ('title', 'topic', 'content_count', 'is_active', 'created_at')
    list_filter = ('topic', 'is_active', 'created_at')
    search_fields = ('title', 'description', 'topic__title')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('created_at', 'updated_at', 'content_count_display')
    fieldsets = (
        (None, {
            'fields': ('topic', 'title', 'slug', 'description', 'image', 'is_active')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at', 'content_count_display'),
            'classes': ('collapse',)
        }),
    )
    inlines = [ContentInline]
    
    def content_count(self, obj):
        return obj.contents.count()
    content_count.short_description = 'Contents'
    
    def content_count_display(self, obj):
        count = obj.contents.count()
        url = (reverse('admin:spirituality_content_changelist')
               + f'?subtopic__id__exact={obj.id}')
        return format_html('<a href="{}">{} Contents</a>', url, count)
    content_count_display.short_description = 'Contents'

@admin.register(Content)
class ContentAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtopic', 'is_featured', 'is_active', 'created_at')
    list_filter = ('is_featured', 'is_active', 'subtopic__topic', 'created_at')
    search_fields = ('title', 'content', 'subtopic__title', 'subtopic__topic__title')
    readonly_fields = ('created_at', 'updated_at', 'preview_link')
    fieldsets = (
        (None, {
            'fields': ('subtopic', 'title', 'slug', 'content', 'image', 'is_featured', 'is_active')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at', 'preview_link'),
            'classes': ('collapse',)
        }),
    )
    
    def preview_link(self, obj):
        if obj.pk:
            url = reverse('spirituality:content_detail', kwargs={
                'topic_slug': obj.subtopic.topic.slug,
                'subtopic_slug': obj.subtopic.slug,
                'pk': obj.pk
            })
            return mark_safe(f'<a href="{url}" target="_blank">View on site</a>')
        return 'Save content first to get a preview link.'
    preview_link.short_description = 'Preview'
