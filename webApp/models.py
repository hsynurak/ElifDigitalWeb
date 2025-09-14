from django.db import models

# Create your models here.
class AboutUs(models.Model):
     short_description = models.CharField(max_length=200, verbose_name="Kısa Açıklama")
     description = models.TextField( verbose_name="Açıklama")
     mission = models.TextField( verbose_name="Misyon")
     vision = models.TextField(verbose_name="Vizyon")
     #why_choose_us = models.TextField()

     def __str__(self):
          return self.short_description
     
class GalleryCategory(models.Model):
     name = models.CharField(max_length=100, verbose_name="Kategori Adı")
     slug = models.SlugField(unique=True, verbose_name="URL")
     created_at = models.DateTimeField(auto_now_add=True)

     def __str__(self):
          return self.name

class GalleryImage(models.Model):
     category = models.ForeignKey(GalleryCategory, on_delete=models.CASCADE, related_name="images", verbose_name="Kategori")
     image = models.ImageField(upload_to="gallery/", verbose_name="Görsel")
     title = models.CharField(max_length=200, verbose_name="Görsel Başlığı", blank=True, null=True)
     created_at = models.DateTimeField(auto_now_add=True)

     def __str__(self):
          return self.title if self.title else f"Görsel {self.id}"
   
class CarouselItem(models.Model):
     title = models.CharField(max_length=200, verbose_name="Başlık")
     description = models.TextField(verbose_name="Açıklama", blank=True, null=True)
     image = models.ImageField(upload_to="carousel/", verbose_name="Görsel")
     order = models.PositiveIntegerField(default=0, verbose_name="Sıra")
     is_active = models.BooleanField(default=True, verbose_name="Aktif mi?")

     class Meta:
          ordering = ["order"]
          verbose_name = "Carousel Öğesi"
          verbose_name_plural = "Carousel Öğeleri"

     def __str__(self):
          return self.title
     
class DesignSteps(models.Model):
     title = models.CharField(max_length=200, verbose_name="Başlık")
     description = models.TextField(verbose_name="Açıklama")
     image = models.ImageField(upload_to="process_steps/", verbose_name="Görsel")
     order = models.PositiveIntegerField(default=0, verbose_name="Sıra")
     reverse_layout = models.BooleanField(default=False, verbose_name="Ters Yerleşim")  # Görsel ve metin sırasını ters çevirmek için

     class Meta:
          ordering = ["order"]  # Sıralama için
          verbose_name = "Süreç Adımı"
          verbose_name_plural = "Süreç Adımları"

     def __str__(self):
          return self.title