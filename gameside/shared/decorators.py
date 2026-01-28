import json

from django.http import JsonResponse

def check_allowed_method(*methods):
    def my_decorator(view):
        def wrapper(request, *args, **kwargs):
            if request.method not in methods:
                return JsonResponse({'error': 'Method not allowed'}, status=405)
            return view(request, *args, **kwargs)

        return wrapper

    return my_decorator


def get_instance_or_404(model, field_name, subject):
    def my_decorator(view):
        def wrapper(request, *args, **kwargs):
            try:
                search_value = next(iter(kwargs.values()))
            except StopIteration:
                return JsonResponse({'error': 'URL param missing'}, status=400)

            # Para que el get pueda interpretar el field_name como un campo de
            # la base de datos, y no una string literal, hay que pasarlo
            # en forma de diccionario
            filters = {field_name: search_value}
            try:
                request.instance = model.objects.get(**filters)
            except model.DoesNotExist:
                return JsonResponse({'error': f'{subject.capitalize()} not found'}, status=404)
            return view(request, *args, **kwargs)

        return wrapper

    return my_decorator


def parse_json_to_python(*expected_fields):
    def my_decorator(view):
        def wrapper(request, *args, **kwargs):
            try:
                payload = json.loads(request.body)
            except json.JSONDecodeError:
                return JsonResponse({'error': 'Invalid JSON body'}, status=400)

            try:
                for field in expected_fields:
                    payload[field]
            except KeyError:
                return JsonResponse({'error': 'Missing required fields'}, status=400)

            request.payload = payload

            return view(request, *args, **kwargs)

        return wrapper

    return my_decorator