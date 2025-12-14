from django.db import models

class AboutPage(models.Model):
    # Main section
    image = models.ImageField(upload_to='about/', verbose_name="Şəkil", blank=True, null=True)
    subtitle = models.CharField(max_length=100, verbose_name="Alt başlıq", blank=True, null=True)
    name = models.CharField(max_length=200, verbose_name="Ad", blank=True, null=True)
    position = models.CharField(max_length=200, verbose_name="Vəzifə", blank=True, null=True)
    intro_text = models.TextField(verbose_name="Giriş mətni", blank=True, null=True)
    description = models.TextField(verbose_name="Təsvir", blank=True, null=True)
    signature = models.ImageField(upload_to='about/', verbose_name="İmza", blank=True, null=True)
    
    # Vision section
    vision_title = models.CharField(max_length=200, verbose_name="Vizyon başlığı", blank=True, null=True)
    vision_description = models.TextField(verbose_name="Vizyon təsviri", blank=True, null=True)
    
    # Statistics
    stat1_number = models.CharField(max_length=50, verbose_name="Statistika 1 rəqəm", blank=True, null=True)
    stat1_text = models.CharField(max_length=100, verbose_name="Statistika 1 mətn", blank=True, null=True)
    stat2_number = models.CharField(max_length=50, verbose_name="Statistika 2 rəqəm", blank=True, null=True)
    stat2_text = models.CharField(max_length=100, verbose_name="Statistika 2 mətn", blank=True, null=True)
    stat3_number = models.CharField(max_length=50, verbose_name="Statistika 3 rəqəm", blank=True, null=True)
    stat3_text = models.CharField(max_length=100, verbose_name="Statistika 3 mətn", blank=True, null=True)
    
    # Experience
    experience_years = models.CharField(max_length=50, verbose_name="Təcrübə illəri", blank=True, null=True)
    experience_text = models.CharField(max_length=100, verbose_name="Təcrübə mətni", blank=True, null=True)
    
    # Contact
    contact_label = models.CharField(max_length=100, verbose_name="Əlaqə etiketi", blank=True, null=True)
    contact_email = models.EmailField(verbose_name="Email", blank=True, null=True)
    
    # Video
    video_image = models.ImageField(upload_to='about/', verbose_name="Video şəkli", blank=True, null=True)
    video_url = models.URLField(verbose_name="Video URL", blank=True, null=True)
    
    class Meta:
        verbose_name = "Haqqımda Səhifəsi"
        verbose_name_plural = "Haqqımda Səhifəsi"
    
    def __str__(self):
        return "Haqqımda Səhifəsi"
