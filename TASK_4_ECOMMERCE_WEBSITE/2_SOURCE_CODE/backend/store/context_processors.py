from django.db.models import Sum

from .models import CartItem, Category


def cart_summary(request):
    count = 0
    if request.user.is_authenticated:
        count = CartItem.objects.filter(user=request.user).aggregate(t=Sum("quantity"))["t"] or 0
    return {
        "cart_item_count": count,
        "nav_categories": Category.objects.all()[:6],
    }
