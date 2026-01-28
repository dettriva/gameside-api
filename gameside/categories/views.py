from shared.decorators import check_allowed_method, get_instance_or_404

from .models import Category
from .serializers import CategorySerializer


@check_allowed_method('GET')
def category_list(request):
    categories = Category.objects.all()
    serializer = CategorySerializer(categories, request=request)
    return serializer.json_response()


@check_allowed_method('GET')
@get_instance_or_404(Category, 'slug', 'category')
def category_detail(request, category_slug: str):
    serializer = CategorySerializer(request.instance, request=request)
    return serializer.json_response()
