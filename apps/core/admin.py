from django.contrib import admin
from django.utils.html import format_html
from .models import SocialLink, SiteLogo, ContactInfo, FooterInfo, PageSEO


# --- SocialLink ---
@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ('get_icon', 'name', 'url')
    list_display_links = ('get_icon', 'name')

    def get_icon(self, obj):
        return f'<i class="{obj.icon_class}" style="font-size:18px;"></i>'
    get_icon.allow_tags = True
    get_icon.short_description = 'İkon'

# --- SiteLogo ---
@admin.register(SiteLogo)
class SiteLogoAdmin(admin.ModelAdmin):
    list_display = ('alt_text', 'image_preview')
    search_fields = ('alt_text',)

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="100" style="border-radius:4px" />', obj.image.url)
        return "-"
    image_preview.short_description = "Logo"


# --- ContactInfo ---
@admin.register(ContactInfo)
class ContactInfoAdmin(admin.ModelAdmin):
    list_display = ('phone', 'email', 'address')
    search_fields = ('phone', 'email', 'address')
    fieldsets = (
        (None, {
            'fields': ('phone', 'email', 'address', 'map_embed')
        }),
    )


# --- FooterInfo ---
@admin.register(FooterInfo)
class FooterInfoAdmin(admin.ModelAdmin):
    list_display = ('title', 'copyright_text', 'creation_text', 'main_text', 'creation_url')
    search_fields = (
        'title',
        'copyright_text',
        'creation_text',
        'main_text',
        'creation_url'
    )


@admin.register(PageSEO)
class PageSEOAdmin(admin.ModelAdmin):
    list_display = ['page_type', 'get_seo_title', 'get_og_title', 'no_index', 'no_follow']
    list_editable = ['no_index', 'no_follow']

    fieldsets = (
        ('Səhifə Məlumatları', {
            'fields': ('page_type',),
        }),
        ('Meta Məlumatları', {
            'fields': ('seo_title', 'seo_description', 'meta_keywords', 'canonical_url'),
        }),
        ('Open Graph', {
            'fields': ('og_title', 'og_description', 'og_image'),
        }),
        ('Brendinq', {
            'fields': ('logo',),
        }),
        ('Robotlar', {
            'fields': ('no_index', 'no_follow'),
        }),
    )

    def get_seo_title(self, obj):
        return obj.seo_title
    get_seo_title.short_description = 'SEO Title'

    def get_og_title(self, obj):
        return obj.og_title
    get_og_title.short_description = 'OG Title'
