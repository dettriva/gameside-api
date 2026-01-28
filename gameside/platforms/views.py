from shared.decorators import check_allowed_method, get_instance_or_404

from .models import Platform
from .serializers import PlatformSerializer


@check_allowed_method('GET')
def platform_list(request):
    platforms = Platform.objects.all()
    serializer = PlatformSerializer(platforms, request=request)
    return serializer.json_response()


@check_allowed_method('GET')
@get_instance_or_404(Platform, 'slug', 'platform')
def platform_detail(request, platform_slug: str):
    serializer = PlatformSerializer(request.instance, request=request)
    return serializer.json_response()
