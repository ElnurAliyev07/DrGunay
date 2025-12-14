from django.urls import path
from .views.home.views import home, contact, about
from .views.blog.views import blog, blog_detail
from .views.service.views import services, service_detail, campaign_detail

urlpatterns = [
    path('', home, name='home'),
    path('contact/', contact, name='contact'),
    path('about/', about, name='about'),
    path('blog/', blog, name='blog'),
    path('blog/<slug:slug>/', blog_detail, name='blog_detail'),
    path('services/', services, name='services'),
    path('service/<slug:slug>/', service_detail, name='service_detail'),
    path('campaign/<slug:slug>/', campaign_detail, name='campaign_detail'),
]
