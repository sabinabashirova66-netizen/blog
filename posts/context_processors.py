from .models import Category

def categories_processor(request):
    return {'site_categories': Category.objects.all()}
