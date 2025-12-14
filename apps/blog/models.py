from django.db import models
from ckeditor_uploader.fields import RichTextUploadingField
from django.utils.text import slugify

class BlogSection(models.Model):
    # Home page blog section
    home_subtitle = models.CharField(max_length=100, verbose_name="Ana səhifə alt başlıq", blank=True, null=True)
    home_title = models.CharField(max_length=200, verbose_name="Ana səhifə başlıq", blank=True, null=True)
    
    # Blog page section
    blog_subtitle = models.CharField(max_length=100, verbose_name="Blog səhifə alt başlıq", blank=True, null=True)
    blog_title = models.CharField(max_length=200, verbose_name="Blog səhifə başlıq", blank=True, null=True)
    
    class Meta:
        verbose_name = "Blog Bölməsi Başlıqları"
        verbose_name_plural = "Blog Bölməsi Başlıqları"
    
    def __str__(self):
        return "Blog Başlıqları"


class Tag(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Tag adı")
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    
    class Meta:
        verbose_name = "Tag"
        verbose_name_plural = "Teqlər"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name


class BlogPost(models.Model):
    # Basic info
    title = models.CharField(max_length=255, verbose_name="Başlıq")
    slug = models.SlugField(max_length=255, unique=True, blank=True, verbose_name="Slug")
    category = models.CharField(max_length=100, verbose_name="Kateqoriya", blank=True)
    image = models.ImageField(upload_to='blog/', verbose_name="Şəkil", blank=True, null=True)
    excerpt = models.TextField(verbose_name="Qısa mətn", blank=True)
    content = models.TextField(verbose_name="Məzmun", blank=True)
    link = models.CharField(max_length=255, verbose_name="Link", default="#", blank=True)
    published_date = models.DateField(verbose_name="Nəşr tarixi", blank=True, null=True)
    order = models.IntegerField(default=0, verbose_name="Sıra")
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    show_on_home = models.BooleanField(default=False, verbose_name="Ana səhifədə göstər")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaradılma tarixi")
    
    # Detail page fields
    author_name = models.CharField(max_length=100, verbose_name="Müəllif adı", blank=True, default="")
    author_image = models.ImageField(upload_to='blog/authors/', verbose_name="Müəllif şəkli", blank=True, null=True)
    banner_image = models.ImageField(upload_to='blog/banners/', verbose_name="Banner şəkil", blank=True, null=True, help_text="Detail səhifə üçün böyük banner")
    description = RichTextUploadingField(default="")
    # Tags
    tags = models.ManyToManyField('Tag', blank=True, verbose_name="Teqlər")
    
    def save(self, *args, **kwargs):
        # Generate slug from title if empty or title has changed
        if not self.slug or not self.slug.strip():
            self.slug = slugify(self.title)
            
            # Make sure the slug is unique
            original_slug = self.slug
            counter = 1
            while BlogPost.objects.filter(slug=self.slug).exclude(pk=self.pk).exists():
                self.slug = f"{original_slug}-{counter}"
                counter += 1
                
        super().save(*args, **kwargs)
    
    def get_tags_list(self):
        return list(self.tags.values_list('name', flat=True))
    
    class Meta:
        verbose_name = "Blog Yazısı"
        verbose_name_plural = "Blog Yazıları"
        ordering = ['-created_at', 'order']
    
    def __str__(self):
        return self.title


class BlogDetailSeo(models.Model):
    post = models.OneToOneField(BlogPost, on_delete=models.CASCADE, related_name='seo')
    meta_title = models.CharField(max_length=255, blank=True, null=True)
    meta_description = models.CharField(max_length=255, blank=True, null=True)
    meta_keywords = models.CharField(max_length=255, blank=True, null=True)
    og_title = models.CharField(max_length=255, blank=True, null=True)
    og_description = models.CharField(max_length=255, blank=True, null=True)
    twitter_title = models.CharField(max_length=255, blank=True, null=True)
    twitter_description = models.CharField(max_length=255, blank=True, null=True)
    og_image = models.ImageField(upload_to='blog_item_details/og/', blank=True, null=True)
    twitter_image = models.ImageField(upload_to='blog_item_details/twitter/', blank=True, null=True)
    logo = models.ImageField(upload_to='blog_item_details/logo/', blank=True, null=True)

    class Meta:
        verbose_name = "Blog Detail SEO"
        verbose_name_plural = "Blog Detail SEOs"

    def get_og_image(self):
        if self.og_image:
            return self.og_image.url
        if self.logo:
            return self.logo.url
        return ''

    def get_twitter_image(self):
        if self.twitter_image:
            return self.twitter_image.url
        if self.logo:
            return self.logo.url
        return ''
