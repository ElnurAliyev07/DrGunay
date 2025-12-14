from django.contrib import admin
from .models import AboutPage

@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    list_display = ['__str__']
    
    def has_add_permission(self, request):
        # Yalnız 1 obyekt yaradıla bilər
        return not AboutPage.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        # Silinməsinə icazə verilmir
        return False
