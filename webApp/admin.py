from django.contrib import admin
from .models import AboutUs, GalleryCategory, GalleryImage, CarouselItem, DesignSteps

# Register your models here.

@admin.register(AboutUs)
class AboutUsAdmin(admin.ModelAdmin):
    list_display = ('short_description','description', 'mission', 'vision')
    #search_fields = ('short_description', 'mision', 'vision')
    
@admin.register(GalleryCategory)
class GalleryCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "created_at")
    prepopulated_fields = {"slug": ("name",)}

@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "created_at")
    list_filter = ("category",)
    search_fields = ("title",)
    
@admin.register(CarouselItem)
class CarouselItemAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "is_active", 'description', 'image',)
    list_editable = ("order", "is_active")
    search_fields = ("title",)
    
@admin.register(DesignSteps)
class ProcessStepAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "reverse_layout", 'description', 'image',)
    list_editable = ("order", "reverse_layout")
    search_fields = ("title",)