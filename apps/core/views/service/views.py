from django.shortcuts import render, get_object_or_404
from apps.service.models import Service, ServicePromotion, ServiceSection


def services(request):
    services = Service.objects.filter(is_active=True).order_by('order')
    promotions = ServicePromotion.objects.filter(is_active=True).order_by('order')
    service_section = ServiceSection.objects.first()
    
    context = {
        'services': services,
        'promotions': promotions,
        'service_section': service_section,
    }
    return render(request, 'pages/service/services.html', context)


def service_detail(request, slug):
    # Try to get by slug first, if not found try by slugified title
    try:
        service = get_object_or_404(Service.objects.prefetch_related('tags'), slug=slug, is_active=True)
    except:
        service = get_object_or_404(Service.objects.prefetch_related('tags'), title__iexact=slug.replace('-', ' '), is_active=True)
    
    # Get related services (excluding current)
    related_services = Service.objects.filter(is_active=True).exclude(pk=service.pk).order_by('order')[:3]
    service_seo = getattr(service, 'seo', None)
    
    if service_seo:
        # Build absolute URLs for images
        if service_seo.og_image:
            service_seo.og_image = request.build_absolute_uri(service_seo.og_image.url)
            
        if service_seo.twitter_image:
            service_seo.twitter_image = request.build_absolute_uri(service_seo.twitter_image.url)
            
        if service_seo.logo:
            service_seo.logo_url = request.build_absolute_uri(service_seo.logo.url)
    context = {
        'service': service,
        'related_services': related_services,
        'service_seo': service_seo,
    }
    return render(request, 'pages/service/service-detail.html', context)


def campaign_detail(request, slug):
    # Try to get by slug first, if not found try by slugified title
    try:
        campaign = get_object_or_404(ServicePromotion.objects.prefetch_related('tags'), slug=slug, is_active=True)
    except:
        campaign = get_object_or_404(ServicePromotion.objects.prefetch_related('tags'), title__iexact=slug.replace('-', ' '), is_active=True)
    
    # Get related campaigns (excluding current)
    related_campaigns = ServicePromotion.objects.filter(is_active=True).exclude(pk=campaign.pk).order_by('order')[:3]
    campaign_seo = getattr(campaign, 'seo', None)
    
    if campaign_seo:
        # Build absolute URLs for images
        if campaign_seo.og_image:
            campaign_seo.og_image = request.build_absolute_uri(campaign_seo.og_image.url)
            
        if campaign_seo.twitter_image:
            campaign_seo.twitter_image = request.build_absolute_uri(campaign_seo.twitter_image.url)
            
        if campaign_seo.logo:
            campaign_seo.logo_url = request.build_absolute_uri(campaign_seo.logo.url)
    context = {
        'campaign': campaign,
        'related_campaigns': related_campaigns,
        'campaign_seo': campaign_seo,
    }
    return render(request, 'pages/service/campaign-detail.html', context)