import re
from datetime import datetime

from django.http import JsonResponse

import shared.decorators as shdecor
from games.models import Game
from games.serializers import GameSerializer
from users.decorators import auth_required

from .models import Order
from .serializers import OrderSerializer


@shdecor.check_allowed_method('POST')
@auth_required
def add_order(request):
    order = Order.objects.create(user=request.user)
    return JsonResponse({'id': order.pk})


@shdecor.check_allowed_method('GET')
@auth_required
@shdecor.get_instance_or_404(Order, 'pk', 'order')
def order_detail(request, order_pk):
    order = request.instance

    if order.user != request.user:
        return JsonResponse({'error': 'User is not the owner of requested order'}, status=403)

    serializer = OrderSerializer(order, request=request)
    return serializer.json_response()


@shdecor.check_allowed_method('GET')
@auth_required
@shdecor.get_instance_or_404(Order, 'pk', 'order')
def order_game_list(request, order_pk):
    order = request.instance

    if order.user != request.user:
        return JsonResponse({'error': 'User is not the owner of requested order'}, status=403)

    games = order.games.all()
    serializer = GameSerializer(games, request=request)
    return serializer.json_response()


@shdecor.check_allowed_method('POST')
@shdecor.parse_json_to_python('game-slug')
@auth_required
@shdecor.get_instance_or_404(Order, 'pk', 'order')
def add_game_to_order(request, order_pk):
    try:
        game_slug = request.payload['game-slug']
        game = Game.objects.get(slug=game_slug)
    except Game.DoesNotExist:
        return JsonResponse({'error': 'Game not found'}, status=404)

    order = request.instance

    if order.user != request.user:
        return JsonResponse({'error': 'User is not the owner of requested order'}, status=403)

    if not game.stock:
        return JsonResponse({'error': 'Game out of stock'}, status=400)

    order.games.add(game)
    order.save()
    
    game.stock -= 1
    game.save()

    return JsonResponse({'num-games-in-order': order.games.count()})


@shdecor.check_allowed_method('POST')
@shdecor.parse_json_to_python('status')
@auth_required
@shdecor.get_instance_or_404(Order, 'pk', 'order')
def change_order_status(request, order_pk):
    STATUS_AVAILABLES = (-1, 2)
    new_status = request.payload['status']
    order = request.instance

    if order.user != request.user:
        return JsonResponse({'error': 'User is not the owner of requested order'}, status=403)

    if new_status not in STATUS_AVAILABLES:
        return JsonResponse({'error': 'Invalid status'}, status=400)

    if order.status != order.Status.INITIATED:
        return JsonResponse(
            {'error': 'Orders can only be confirmed/cancelled when initiated'}, status=400
        )

    order.status = new_status
    order.save()

    change = 1 if new_status == -1 else -1

    for game in order.games.all():
        game.stock += change
        game.save()

    return JsonResponse({'status': order.status_to_str()})


@shdecor.check_allowed_method('POST')
@shdecor.parse_json_to_python('card-number', 'exp-date', 'cvc')
@auth_required
@shdecor.get_instance_or_404(Order, 'pk', 'order')
def pay_order(request, order_pk):
    CARD_NUMBER_EXPRESSION = r'\d{4}-\d{4}-\d{4}-\d{4}'
    EXPIRATION_DATE_EXPRESSION = r'\d{2}/\d{4}'
    CVC_EXPRESSION = r'\d{3}'

    order = request.instance
    card_number = request.payload['card-number']
    exp_date = request.payload['exp-date']
    cvc = request.payload['cvc']

    if order.user != request.user:
        return JsonResponse({'error': 'User is not the owner of requested order'}, status=403)

    if order.status != order.Status.CONFIRMED:
        return JsonResponse({'error': 'Orders can only be paid when confirmed'}, status=400)

    if not re.fullmatch(CARD_NUMBER_EXPRESSION, card_number):
        return JsonResponse({'error': 'Invalid card number'}, status=400)

    if not re.fullmatch(EXPIRATION_DATE_EXPRESSION, exp_date):
        return JsonResponse({'error': 'Invalid expiration date'}, status=400)

    if not re.fullmatch(CVC_EXPRESSION, cvc):
        return JsonResponse({'error': 'Invalid CVC'}, status=400)

    exp = datetime.strptime(exp_date, '%m/%Y')
    now = datetime.now()

    if (exp.year, exp.month) < (now.year, now.month):
        return JsonResponse({'error': 'Card expired'}, status=400)

    order.status = order.Status.PAID
    order.save()

    return JsonResponse({'status': order.status_to_str(), 'key': order.get_key()})
