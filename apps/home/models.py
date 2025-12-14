from django.db import models

# Create your models here.
class Hero(models.Model):
    title = models.CharField(max_length=255, blank=True, null=True)
    hero_image = models.ImageField(upload_to='hero_image', blank=True, null=True)
    preloader_text = models.CharField(max_length=255, blank=True, null=True)
    num = models.CharField(max_length=255, blank=True, null=True, default="1.2k+")
    num_text = models.CharField(max_length=255, blank=True, null=True, default="Məmnun pasiyent")

    class Meta:
        verbose_name = "Hero"
        verbose_name_plural = "Hero"



class About(models.Model):
    title = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    about_image = models.ImageField(upload_to='about_image', blank=True, null=True)
    year = models.CharField(max_length=255, blank=True, null=True, default="12+")

    class Meta:
        verbose_name = "About"
        verbose_name_plural = "Haqqında"


class AboutItem(models.Model):
    about = models.ForeignKey(About, on_delete=models.CASCADE)
    num = models.CharField(max_length=255, blank=True, null=True)
    num_text = models.CharField(max_length=255, blank=True, null=True)


class FeatureSection(models.Model):
    title = models.CharField(max_length=255, verbose_name="Başlıq", default="Üstünlüklər")
    subtitle = models.CharField(max_length=255, verbose_name="Alt başlıq", default="Niyə məni seçməlisiniz?")
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    
    class Meta:
        verbose_name = "Üstünlük Bölməsi"
        verbose_name_plural = "Üstünlük Bölmələri"
    
    def __str__(self):
        return self.title


class FeatureTab(models.Model):
    section = models.ForeignKey(FeatureSection, on_delete=models.CASCADE, verbose_name="Bölmə")
    title = models.CharField(max_length=255, verbose_name="Tab Başlığı")
    tab_id = models.CharField(max_length=100, verbose_name="Tab ID", help_text="Məsələn: experience_tab")
    heading = models.CharField(max_length=255, verbose_name="Məzmun Başlığı")
    description = models.TextField(verbose_name="Təsvir", blank=True)
    order = models.IntegerField(default=0, verbose_name="Sıra")
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    
    class Meta:
        verbose_name = "Üstünlük Tabı"
        verbose_name_plural = "Üstünlük Tabları"
        ordering = ['order']
    
    def __str__(self):
        return self.title


class FeatureItem(models.Model):
    tab = models.ForeignKey(FeatureTab, on_delete=models.CASCADE, verbose_name="Tab")
    text = models.CharField(max_length=255, verbose_name="Mətn")
    order = models.IntegerField(default=0, verbose_name="Sıra")
    
    class Meta:
        verbose_name = "Üstünlük Elementi"
        verbose_name_plural = "Üstünlük Elementləri"
        ordering = ['order']
    
    def __str__(self):
        return self.text


class Service(models.Model):
    title = models.CharField(max_length=255, verbose_name="Başlıq")
    description = models.TextField(verbose_name="Təsvir")
    say_me = models.CharField(max_length=255, verbose_name="Ürək ritm pozğunluqları ilə bağlı suallarınız üçün əlaqə saxlayın.")
    
    class Meta:
        verbose_name = "Xidmət"
        verbose_name_plural = "Xidmətlər"
    
    def __str__(self):
        return self.title


# class Feedback(models.Model):
#     title = models.CharField(max_length=255, verbose_name="Başlıq", default="Rəylər")
#     subtitle = models.CharField(max_length=255, verbose_name="Alt başlıq", default="Pasiyent rəyləri")
    
#     class Meta:
#         verbose_name = "Məlumat"
#         verbose_name_plural = "Pasiyent Rəyləri Başlığı"
    
#     def __str__(self):
#         return self.title


class Testimonial(models.Model):
    author_name = models.CharField(max_length=255, verbose_name="Ad Soyad")
    text = models.TextField(verbose_name="Rəy")
    order = models.IntegerField(default=0, verbose_name="Sıra")
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    
    class Meta:
        verbose_name = "Pasiyent Rəyi"
        verbose_name_plural = "Pasiyent Rəyləri"
        ordering = ['order']
    
    def __str__(self):
        return f"{self.author_name} - {self.text[:50]}..."
