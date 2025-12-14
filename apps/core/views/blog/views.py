from django.shortcuts import render, get_object_or_404
from apps.blog.models import BlogPost, BlogSection

def blog(request):
    blog_posts = BlogPost.objects.filter(is_active=True).order_by('-created_at', 'order')
    blog_section = BlogSection.objects.first()
    
    context = {
        'blog_posts': blog_posts,
        'blog_section': blog_section,
    }
    return render(request, 'pages/blog/blog.html', context)


def blog_detail(request, slug):
    from django.utils.text import slugify
    
    # Try to get by slug first, if not found try by slugified title
    try:
        blog_post = get_object_or_404(BlogPost.objects.prefetch_related('tags'), slug=slug, is_active=True)
    except:
        blog_post = get_object_or_404(BlogPost.objects.prefetch_related('tags'), title__iexact=slug.replace('-', ' '), is_active=True)
    
    # Get related blog posts (excluding current)
    related_posts = BlogPost.objects.filter(is_active=True).exclude(pk=blog_post.pk).order_by('-created_at')[:3]
    
    # Get tags for the blog post
    tags_list = blog_post.tags.all()
    blog_seo = getattr(blog_post, 'seo', None)
    
    if blog_seo:
        # Build absolute URLs for images
        if blog_seo.og_image:
            blog_seo.og_image = request.build_absolute_uri(blog_seo.og_image.url)
            
        if blog_seo.twitter_image:
            blog_seo.twitter_image = request.build_absolute_uri(blog_seo.twitter_image.url)
            
        if blog_seo.logo:
            blog_seo.logo_url = request.build_absolute_uri(blog_seo.logo.url)
    context = {
        'blog_post': blog_post,
        'related_posts': related_posts,
        'tags_list': tags_list,
        'blog_seo': blog_seo,
    }
    return render(request, 'pages/blog/blog-detail.html', context)