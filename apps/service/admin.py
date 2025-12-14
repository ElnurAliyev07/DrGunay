from django.contrib import admin
from .models import Service, ServicePromotion, ServiceSection, ServiceTag, ServiceDetailSeo


@admin.register(ServiceTag)
class ServiceTagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'availability', 'show_on_home', 'order', 'is_active')
    list_filter = ('availability', 'is_active', 'show_on_home', 'tags')
    list_editable = ('show_on_home', 'is_active')
    search_fields = ('title', 'description')
    ordering = ('order',)
    filter_horizontal = ('tags',)


@admin.register(ServicePromotion)
class ServicePromotionAdmin(admin.ModelAdmin):
    list_display = ('title', 'discounted_price', 'discount_percentage', 'badge_type', 'gradient_color', 'order', 'is_active')
    list_filter = ('badge_type', 'gradient_color', 'is_active', 'tags')
    search_fields = ('title', 'description')
    ordering = ('order',)
    filter_horizontal = ('tags',)


@admin.register(ServiceSection)
class ServiceSectionAdmin(admin.ModelAdmin):
    list_display = ['__str__']
    
    def has_add_permission(self, request):
        # Yalnız 1 obyekt yaradıla bilər
        return not ServiceSection.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        # Silinməsinə icazə verilmir
        return False


@admin.register(ServiceDetailSeo)
class ServiceDetailSeoAdmin(admin.ModelAdmin):
    """
    ServiceDetailSeo-nu səliqəli idarə etmək üçün.
    """
    list_display = ('get_service_title', 'get_meta_title', 'service', 'meta_keywords_preview')

    list_per_page = 20
    readonly_fields = ('service',)  # Post-u dəyişməmək üçün
    
    fieldsets = (
        ('Əsas Məlumatlar', {
            'fields': ('service',),
            'classes': ('wide',),
        }),
        ('Meta Tags', {
            'fields': ('meta_title', 'meta_description', 'meta_keywords'),
            'classes': ('wide',),
            'description': 'Ana səhifə meta tagları.',
        }),
        ('Open Graph (Facebook)', {
            'fields': ('og_title', 'og_description', 'og_image'),
            'classes': ('collapse',),
            'description': 'Sosial şəbəkələr üçün Open Graph meta tagları.',
        }),
        ('Twitter Cards', {
            'fields': ('twitter_title', 'twitter_description', 'twitter_image'),
            'classes': ('collapse',),
            'description': 'Twitter üçün meta taglar.',
        }),
        ('Əlavə Şəkillər', {
            'fields': ('logo',),
            'classes': ('collapse',),
            'description': 'Ümumi logo və ya fallback şəkil.',
        }),
    )
    
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "service":
            # Yalnız SEO olmayan (seo_id=None) və aktiv post-ları göstər
            kwargs["queryset"] = Service.objects.filter(seo__isnull=True, is_active=True)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)
    
    def get_meta_title(self, obj):
        return obj.meta_title or "No Meta Title"
    get_meta_title.short_description = 'Meta Başlıq'
    
    def get_service_title(self, obj):
        return obj.service.title if obj.service else "No Service"
    get_service_title.short_description = 'Xidmət Başlıq'
    
    def meta_keywords_preview(self, obj):
        if obj.meta_keywords:
            return obj.meta_keywords[:50] + '...' if len(obj.meta_keywords) > 50 else obj.meta_keywords
        return "No Keywords"
    meta_keywords_preview.short_description = 'Açar Sözlər (Qısa)'
    
    def get_readonly_fields(self, request, obj=None):
        if obj:  # Editing an existing object
            return ('service',)
        return ()