from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import CartItem
from products.models import Product


@login_required
def add_to_cart(request, product_id):
    product = Product.objects.get(id=product_id)

    cart_item, created = CartItem.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        cart_item.quantity += 1

    cart_item.save()
    return redirect('cart')


@login_required
def cart(request):
    items = CartItem.objects.filter(user=request.user)

    total = sum(item.total_price() for item in items)

    return render(request, 'orders/cart.html', {
        'items': items,
        'total': total
    })

@login_required
def update_cart(request, item_id):
    item = CartItem.objects.get(id=item_id, user=request.user)
    action = request.GET.get('action')

    if action == 'increase':
        item.quantity += 1
        item.save()

    elif action == 'decrease':
        if item.quantity > 1:
            item.quantity -= 1
            item.save()
        else:
            item.delete()

    return redirect('cart')
