from django.shortcuts import render
from apps.home.models import Hero, About, FeatureSection, Testimonial, Service
from apps.blog.models import BlogPost, BlogSection
from apps.about.models import AboutPage
from apps.service.models import Service as ServiceModel

def home(request):
    hero = Hero.objects.first()
    about = About.objects.first()
    
    # Get the first active feature section with its related tabs and items
    feature_section = FeatureSection.objects.filter(is_active=True).prefetch_related(
        'featuretab_set__featureitem_set'
    ).first()
    
    # Get home services, testimonials, and blog posts
    service = Service.objects.first()
    home_services = ServiceModel.objects.filter(is_active=True, show_on_home=True).order_by('order')
    testimonials = Testimonial.objects.filter(is_active=True).order_by('order')
    blog_posts = BlogPost.objects.filter(is_active=True, show_on_home=True).order_by('-created_at', 'order')[:4]
    blog_section = BlogSection.objects.first()
    
    context = {
        'hero': hero,
        'about': about,
        'feature_section': feature_section,
        'service': service,
        'home_services': home_services,
        'testimonials': testimonials,
        'blog_posts': blog_posts,
        'blog_section': blog_section,
    }
    return render(request, 'pages/home/home.html', context)

def contact(request):
    return render(request, 'pages/home/contact.html')

def about(request):
    about_page = AboutPage.objects.first()
    feature_section = FeatureSection.objects.filter(is_active=True).prefetch_related(
        'featuretab_set__featureitem_set'
    ).first()
    testimonials = Testimonial.objects.filter(is_active=True).order_by('order')
    context = {
        'about_page': about_page,
        'feature_section': feature_section,
        'testimonials': testimonials,
    }
    return render(request, 'pages/about/about.html', context)

def custom_page_not_found(request, exception):
    return render(request, '404.html', status=404)