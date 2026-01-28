from django.http import JsonResponse

import shared.decorators as shdecor
from users.decorators import auth_required

from .models import Game, Review
from .serializers import GameSerializer, ReviewSerializer


@shdecor.check_allowed_method('GET')
def game_list(request):
    games = Game.objects.all()

    if category :=  request.GET.get('category'):
        games = games.filter(category__slug=category)
    if platform := request.GET.get('platform'):
        games = games.filter(platforms__slug=platform)

    serializer = GameSerializer(games, request=request)
    return serializer.json_response()


@shdecor.check_allowed_method('GET')
@shdecor.get_instance_or_404(Game, 'slug', 'Game')
def game_detail(request, game_slug: str):
    serializer = GameSerializer(request.instance, request=request)
    return serializer.json_response()


@shdecor.check_allowed_method('GET')
@shdecor.get_instance_or_404(Game, 'slug', 'Game')
def review_list(request, game_slug: str):
    game = request.instance
    reviews = game.reviews.all()
    serializer = ReviewSerializer(reviews, request=request)
    return serializer.json_response()


@shdecor.check_allowed_method('GET')
@shdecor.get_instance_or_404(Review, 'pk', 'Review')
def review_detail(request, review_pk):
    review = request.instance
    serializer = ReviewSerializer(review, request=request)
    return serializer.json_response()


@shdecor.check_allowed_method('POST')
@shdecor.parse_json_to_python('rating', 'comment')
@auth_required
@shdecor.get_instance_or_404(Game, 'slug', 'Game')
def add_review(request, game_slug: str):
    game = request.instance
    rating = request.payload['rating']
    comment = request.payload['comment']

    if rating < 0 or rating > 5:
        return JsonResponse({'error': 'Rating is out of range'}, status=400)

    review = Review.objects.create(
        rating=rating,
        comment=comment,
        game=game,
        author=request.user,
    )
    return JsonResponse({'id': review.pk})
