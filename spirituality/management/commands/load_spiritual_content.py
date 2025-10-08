from django.core.management.base import BaseCommand
from spirituality.models import Topic, Subtopic, Content
from django.utils.text import slugify

class Command(BaseCommand):
    help = 'Loads sample spiritual content into the database'

    def handle(self, *args, **options):
        # Create topics
        topics_data = [
            {
                'title': 'Meditation',
                'description': 'Explore various meditation techniques and their benefits for mind and body.',
                'meta_title': 'Meditation Techniques & Benefits',
                'meta_description': 'Learn different meditation practices and how they can improve your mental and physical well-being.'
            },
            {
                'title': 'Yoga',
                'description': 'Discover the ancient practice of yoga for physical, mental, and spiritual growth.',
                'meta_title': 'Yoga for Mind, Body & Spirit',
                'meta_description': 'Comprehensive guide to yoga practices, asanas, and their spiritual significance.'
            },
            {
                'title': 'Ayurveda',
                'description': 'The ancient Indian system of medicine and natural healing.',
                'meta_title': 'Ayurveda - Ancient Healing Wisdom',
                'meta_description': 'Learn about Ayurvedic principles, treatments, and lifestyle for holistic health.'
            }
        ]

        subtopics_data = {
            'Meditation': [
                {
                    'title': 'Mindfulness Meditation',
                    'description': 'Learn to be present in the moment with mindfulness techniques.',
                    'meta_title': 'Mindfulness Meditation Guide',
                    'meta_description': 'Step-by-step guide to practicing mindfulness meditation.'
                },
                {
                    'title': 'Transcendental Meditation',
                    'description': 'A simple, natural technique for deep rest and stress reduction.',
                    'meta_title': 'Transcendental Meditation Techniques',
                    'meta_description': 'Learn about the benefits and practice of transcendental meditation.'
                }
            ],
            'Yoga': [
                {
                    'title': 'Hatha Yoga',
                    'description': 'The foundation of all yoga styles, focusing on postures and breathing.',
                    'meta_title': 'Hatha Yoga Poses & Benefits',
                    'meta_description': 'Complete guide to Hatha Yoga postures and their health benefits.'
                },
                {
                    'title': 'Kundalini Yoga',
                    'description': 'A powerful practice for spiritual awakening and energy flow.',
                    'meta_title': 'Kundalini Yoga for Spiritual Growth',
                    'meta_description': 'Unlock your spiritual potential with Kundalini Yoga practices.'
                }
            ],
            'Ayurveda': [
                {
                    'title': 'Doshas',
                    'description': 'Understanding the three doshas: Vata, Pitta, and Kapha.',
                    'meta_title': 'Ayurvedic Doshas Explained',
                    'meta_description': 'Learn about the three doshas and how they influence your health.'
                },
                {
                    'title': 'Ayurvedic Herbs',
                    'description': 'Healing herbs and their uses in Ayurvedic medicine.',
                    'meta_title': 'Ayurvedic Herbs & Their Benefits',
                    'meta_description': 'Comprehensive guide to Ayurvedic herbs and their healing properties.'
                }
            ]
        }

        contents_data = {
            'Mindfulness Meditation': [
                {
                    'title': 'Getting Started with Mindfulness',
                    'content': """
                    <h2>Introduction to Mindfulness</h2>
                    <p>Mindfulness is the practice of being fully present in the moment, aware of where we are and what we're doing, without being overly reactive or overwhelmed by what's going on around us.</p>
                    <h3>Basic Practice</h3>
                    <ol>
                        <li>Find a quiet and comfortable place</li>
                        <li>Sit in a comfortable position</li>
                        <li>Focus on your breath</li>
                        <li>Gently bring your attention back when it wanders</li>
                    </ol>
                    """,
                    'is_featured': True,
                    'meta_title': 'Mindfulness Meditation for Beginners',
                    'meta_description': 'Learn the basics of mindfulness meditation and how to start your practice.'
                }
            ],
            'Transcendental Meditation': [
                {
                    'title': 'The Science of TM',
                    'content': """
                    <h2>Understanding Transcendental Meditation</h2>
                    <p>Transcendental Meditation (TM) is a simple, natural technique practiced 20 minutes twice each day while sitting comfortably with the eyes closed.</p>
                    <h3>Benefits</h3>
                    <ul>
                        <li>Reduced stress and anxiety</li>
                        <li>Improved focus and clarity</li>
                        <li>Lower blood pressure</li>
                        <li>Increased creativity</li>
                    </ul>
                    """,
                    'is_featured': True,
                    'meta_title': 'Transcendental Meditation Benefits',
                    'meta_description': 'Discover the science-backed benefits of Transcendental Meditation.'
                }
            ]
        }

        # Create topics and subtopics
        for topic_data in topics_data:
            # Generate a base slug and ensure it's not too long
            base_slug = slugify(topic_data['title'])[:50]
            slug = base_slug
            counter = 1
            
            # Ensure the slug is unique
            while Topic.objects.filter(slug=slug).exists():
                slug = f"{base_slug[:45]}-{counter}"  # Leave room for counter
                counter += 1
                
            topic, created = Topic.objects.get_or_create(
                title=topic_data['title'],
                defaults={
                    'description': topic_data['description'],
                    'slug': slug,
                    'meta_title': topic_data['meta_title'],
                    'meta_description': topic_data['meta_description']
                }
            )
            
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created topic: {topic.title}'))
                
                # Create subtopics for this topic
                for subtopic_data in subtopics_data.get(topic.title, []):
                    # Generate a base slug for subtopic
                    subtopic_slug = f"{slugify(topic.title)[:20]}-{slugify(subtopic_data['title'])[:25]}"
                    subtopic_slug = subtopic_slug[:50]  # Ensure total length is within limit
                    counter = 1
                    
                    # Ensure the slug is unique
                    while Subtopic.objects.filter(slug=subtopic_slug).exists():
                        subtopic_slug = f"{subtopic_slug[:45]}-{counter}"
                        counter += 1
                        
                    subtopic = Subtopic.objects.create(
                        topic=topic,
                        **subtopic_data,
                        slug=subtopic_slug
                    )
                    self.stdout.write(self.style.SUCCESS(f'  - Created subtopic: {subtopic.title}'))
                    
                    # Create contents for this subtopic
                    for content_data in contents_data.get(subtopic.title, []):
                        # Generate a base slug for content
                        content_slug = f"{slugify(topic.title)[:15]}-{slugify(subtopic.title)[:15]}-{slugify(content_data['title'])[:15]}"
                        content_slug = content_slug[:50]  # Ensure total length is within limit
                        counter = 1
                        
                        # Ensure the slug is unique
                        while Content.objects.filter(slug=content_slug).exists():
                            content_slug = f"{content_slug[:45]}-{counter}"
                            counter += 1
                            
                        Content.objects.create(
                            subtopic=subtopic,
                            **content_data,
                            slug=content_slug
                        )
                        self.stdout.write(self.style.SUCCESS(f'    - Added content: {content_data["title"]}'))
            else:
                self.stdout.write(self.style.WARNING(f'Topic already exists: {topic.title}'))

        self.stdout.write(self.style.SUCCESS('Successfully loaded spiritual content!'))
