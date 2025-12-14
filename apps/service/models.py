from django.db import models
from django.utils.text import slugify
from ckeditor_uploader.fields import RichTextUploadingField


class ServiceTag(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Tag adı")
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    
    class Meta:
        verbose_name = "Xidmət Tagi"
        verbose_name_plural = "Xidmət Tagləri"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name


class ServiceSection(models.Model):
    # Services section headers
    services_subtitle = models.CharField(max_length=100, verbose_name="Xidmətlər alt başlıq", default="Xidmətlər", blank=True)
    services_title = models.CharField(max_length=200, verbose_name="Xidmətlər başlıq", default="Aritmologiya Xidmətləri", blank=True)
    services_description = models.TextField(verbose_name="Xidmətlər təsviri", blank=True)
    
    # Campaigns section headers
    campaigns_subtitle = models.CharField(max_length=100, verbose_name="Kampaniyalar alt başlıq", default="Kampaniyalar", blank=True)
    campaigns_title = models.CharField(max_length=200, verbose_name="Kampaniyalar başlıq", default="Spesial Təkliflər", blank=True)
    campaigns_description = models.TextField(verbose_name="Kampaniyalar təsviri", blank=True)
    
    # Note section at the bottom
    note_text = models.TextField(verbose_name="Qeyd mətni", blank=True, help_text="Kampaniyalar bölməsinin sonundakı qeyd")
    
    class Meta:
        verbose_name = "Xidmət Bölməsi Başlıqları"
        verbose_name_plural = "Xidmət Bölməsi Başlıqları"
    
    def __str__(self):
        return "Xidmət Başlıqları"


class Service(models.Model):
    AVAILABILITY_CHOICES = [
        ('online', 'Yalnız Online'),
        ('offline', 'Yalnız Offline'),
        ('both', 'Online və Offline'),
    ]
    
    title = models.CharField(max_length=255, verbose_name="Xidmət Adı", blank=True)
    slug = models.SlugField(max_length=255, unique=True, blank=True, verbose_name="Slug")
    description = models.TextField(verbose_name="Təsvir", blank=True)
    icon = models.CharField(max_length=100, verbose_name="İkon", help_text="FontAwesome class: fas fa-stethoscope", blank=True)
    icon_color = models.CharField(max_length=50, verbose_name="İkon Rəngi", default="text-primary", blank=True)
    price = models.CharField(max_length=100, verbose_name="Qiymət", help_text="Məsələn: 50 ₼ və ya 80-120 ₼", blank=True)
    availability = models.CharField(max_length=20, choices=AVAILABILITY_CHOICES, default='both', verbose_name="Mövcudluq", blank=True)
    order = models.IntegerField(default=0, verbose_name="Sıra")
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    show_on_home = models.BooleanField(default=False, verbose_name="Ana səhifədə göstər")
    
    # Detail page fields
    detailed_description = RichTextUploadingField(verbose_name="Ətraflı təsvir", blank=True, default="")
    tags = models.ManyToManyField('ServiceTag', blank=True, verbose_name="Taglər")
    
    def save(self, *args, **kwargs):
        # Generate slug from title if empty or title has changed
        if not self.slug or not self.slug.strip():
            self.slug = slugify(self.title)
            
            # Make sure the slug is unique
            original_slug = self.slug
            counter = 1
            while self.__class__.objects.filter(slug=self.slug).exclude(pk=getattr(self, 'pk', None)).exists():
                self.slug = f"{original_slug}-{counter}"
                counter += 1
                
        super().save(*args, **kwargs)
    
    class Meta:
        verbose_name = "Xidmət"
        verbose_name_plural = "Xidmətlər"
        ordering = ['order']
    
    def __str__(self):
        return self.title


class ServiceDetailSeo(models.Model):
    service = models.OneToOneField(Service, on_delete=models.CASCADE, related_name='seo')
    meta_title = models.CharField(max_length=255, blank=True, null=True)
    meta_description = models.CharField(max_length=255, blank=True, null=True)
    meta_keywords = models.CharField(max_length=255, blank=True, null=True)
    og_title = models.CharField(max_length=255, blank=True, null=True)
    og_description = models.CharField(max_length=255, blank=True, null=True)
    twitter_title = models.CharField(max_length=255, blank=True, null=True)
    twitter_description = models.CharField(max_length=255, blank=True, null=True)
    og_image = models.ImageField(upload_to='service_item_details/og/', blank=True, null=True)
    twitter_image = models.ImageField(upload_to='service_item_details/twitter/', blank=True, null=True)
    logo = models.ImageField(upload_to='service_item_details/logo/', blank=True, null=True)

    class Meta:
        verbose_name = "Xidmət Detail SEO"
        verbose_name_plural = "Xidmət Detail SEOs"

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



class ServicePromotion(models.Model):
    BADGE_CHOICES = [
        ('popular', 'Populyar'),
        ('free', 'Pulsuz'),
        ('new', 'Yeni'),
        ('limited', 'Məhdud'),
    ]
    
    GRADIENT_CHOICES = [
        ('primary', 'Mavi'),
        ('success', 'Yaşıl'),
        ('warning', 'Sarı'),
        ('danger', 'Qırmızı'),
        ('info', 'Açıq Mavi'),
    ]
    
    title = models.CharField(max_length=255, verbose_name="Kampaniya Adı", blank=True)
    slug = models.SlugField(max_length=255, unique=True, blank=True, verbose_name="Slug")
    description = models.TextField(verbose_name="Təsvir", blank=True)
    icon = models.CharField(max_length=100, verbose_name="İkon", help_text="FontAwesome class: fas fa-heartbeat", blank=True)
    original_price = models.CharField(max_length=50, verbose_name="Əvvəlki Qiymət", blank=True)
    discounted_price = models.CharField(max_length=50, verbose_name="Endirimli Qiymət", blank=True)
    discount_percentage = models.CharField(max_length=20, verbose_name="Endirim Faizi", blank=True, help_text="Məsələn: 25%")
    badge_type = models.CharField(max_length=20, choices=BADGE_CHOICES, blank=True, verbose_name="Etiket Tipi")
    gradient_color = models.CharField(max_length=20, choices=GRADIENT_CHOICES, default='primary', verbose_name="Gradient Rəng")
    end_date = models.CharField(max_length=100, verbose_name="Bitmə Tarixi", blank=True, help_text="Məsələn: 30 Noyabr 2025")
    remaining_slots = models.CharField(max_length=50, verbose_name="Qalan Yerlər", blank=True, help_text="Məsələn: Yalnız 10 yer qalıb")
    additional_info = models.TextField(verbose_name="Əlavə Məlumat", blank=True)
    button_text = models.CharField(max_length=100, verbose_name="Düymə Mətni", default="Sifariş et")
    button_url = models.CharField(max_length=255, verbose_name="Düymə URL", default="#")
    order = models.IntegerField(default=0, verbose_name="Sıra")
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    
    # Detail page fields
    detailed_description = RichTextUploadingField(verbose_name="Ətraflı təsvir", blank=True, default="")
    tags = models.ManyToManyField('ServiceTag', blank=True, verbose_name="Taglər")
    
    def save(self, *args, **kwargs):
        # Generate slug from title if empty or title has changed
        if not self.slug or not self.slug.strip():
            self.slug = slugify(self.title)
            
            # Make sure the slug is unique
            original_slug = self.slug
            counter = 1
            while self.__class__.objects.filter(slug=self.slug).exclude(pk=getattr(self, 'pk', None)).exists():
                self.slug = f"{original_slug}-{counter}"
                counter += 1
                
        super().save(*args, **kwargs)
    
    class Meta:
        verbose_name = "Xidmət Kampaniyası"
        verbose_name_plural = "Xidmət Kampaniyaları"
        ordering = ['order']
    
    def __str__(self):
        return self.title
