from django.contrib import admin
from .models import BlogPost, BlogSection, Tag, BlogDetailSeo


@admin.register(BlogSection)
class BlogSectionAdmin(admin.ModelAdmin):
    list_display = ['__str__']
    
    def has_add_permission(self, request):
        # Yalnız 1 obyekt yaradıla bilər
        return not BlogSection.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        # Silinməsinə icazə verilmir
        return False

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'author_name', 'published_date', 'show_on_home', 'order', 'is_active', 'created_at')
    list_filter = ('is_active', 'show_on_home', 'category', 'published_date', 'tags')
    list_editable = ('show_on_home', 'is_active')
    search_fields = ('title', 'content', 'excerpt', 'author_name')
    ordering = ('-created_at', 'order')
    date_hierarchy = 'created_at'
    filter_horizontal = ('tags',)
    
    fieldsets = (
        ('Əsas Məlumat', {
            'fields': ('title', 'category', 'image', 'excerpt', 'content', 'published_date', 'order', 'is_active', 'show_on_home')
        }),
        ('Detail Səhifə', {
            'fields': ('author_name', 'author_image', 'banner_image', 'description', 'tags'),
            'classes': ('collapse',)
        }),
    )


@admin.register(BlogDetailSeo)
class BlogDetailSeoAdmin(admin.ModelAdmin):
    """
    BlogDetailSeo-nu səliqəli idarə etmək üçün.
    """
    list_display = ('get_post_title', 'get_meta_title', 'post', 'meta_keywords_preview')

    list_per_page = 20
    readonly_fields = ('post',)  # Post-u dəyişməmək üçün
    
    fieldsets = (
        ('Əsas Məlumatlar', {
            'fields': ('post',),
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
        if db_field.name == "post":
            # Yalnız SEO olmayan (seo_id=None) və aktiv post-ları göstər
            kwargs["queryset"] = BlogPost.objects.filter(seo__isnull=True, is_active=True)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)
    
    def get_meta_title(self, obj):
        return obj.meta_title or "No Meta Title"
    get_meta_title.short_description = 'Meta Başlıq'
    
    def get_post_title(self, obj):
        return obj.post.title if obj.post else "No Post"
    get_post_title.short_description = 'Yazı Başlıq'
    
    def meta_keywords_preview(self, obj):
        if obj.meta_keywords:
            return obj.meta_keywords[:50] + '...' if len(obj.meta_keywords) > 50 else obj.meta_keywords
        return "No Keywords"
    meta_keywords_preview.short_description = 'Açar Sözlər (Qısa)'
    
    def get_readonly_fields(self, request, obj=None):
        if obj:  # Editing an existing object
            return ('post',)
        return ()