from django.shortcuts import render
from .models import AboutUs, CarouselItem, GalleryCategory, DesignSteps

# Create your views here.
def base_view(request):
    return render(request, 'pages/main.html')

def home_view(request):
    carousel_items = CarouselItem.objects.filter(is_active=True).order_by("order")
    return render(request, "pages/main.html", {"carousel_items": carousel_items})

def contact_view(request):
    return render(request, 'pages/contact.html')

def about_us_view(request):
    about_us_content = AboutUs.objects.first()
    return render(request, 'pages/about_us.html', {'about_us_content': about_us_content})

def gallery_view(request):
    categories = GalleryCategory.objects.prefetch_related("images").all()
    return render(request, "pages/gallery.html", {"categories": categories})

def services_view(request):
    design_steps = DesignSteps.objects.all()
    return render(request, "pages/services.html", {"design_steps": design_steps})