from django.contrib import admin
from .models import Hero, About, AboutItem, FeatureSection, FeatureTab, FeatureItem, Service, Testimonial

@admin.register(Hero)
class HeroAdmin(admin.ModelAdmin):
    list_display = ('title', 'hero_image', 'preloader_text', 'num', 'num_text')



class AboutItemInline(admin.TabularInline):
    model = AboutItem
    extra = 3 


@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'year', 'about_image')
    inlines = [AboutItemInline]


class FeatureItemInline(admin.TabularInline):
    model = FeatureItem
    extra = 1
    fields = ('text', 'order')


class FeatureTabInline(admin.StackedInline):
    model = FeatureTab
    extra = 1
    fields = ('title', 'tab_id', 'heading', 'description', 'order', 'is_active')
    show_change_link = True


@admin.register(FeatureSection)
class FeatureSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'is_active')
    inlines = [FeatureTabInline]


@admin.register(FeatureTab)
class FeatureTabAdmin(admin.ModelAdmin):
    list_display = ('title', 'section', 'order', 'is_active')
    list_filter = ('section', 'is_active')
    inlines = [FeatureItemInline]


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'say_me')


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('author_name', 'order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('author_name', 'text')
    ordering = ('order',)