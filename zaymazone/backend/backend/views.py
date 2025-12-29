from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from orders.models import CartItem
from users.models import UserProfile
from products.models import Product
from django.contrib import messages


# ---------- HOME ----------
def home(request):
    return render(request, 'home.html')


# ---------- PRODUCTS LIST ----------
def products(request):
    products = Product.objects.all()

    role = None
    if request.user.is_authenticated:
        role = request.user.userprofile.role

    return render(request, 'products/product_list.html', {
        'products': products,
        'role': role
    })


# ---------- PRODUCT DETAIL ----------
def product_detail(request, product_id):
    product = Product.objects.get(id=product_id)
    return render(request, 'products/product_detail.html', {
        'product': product
    })


# ---------- REGISTER ----------
def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        role = request.POST['role']

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        profile = UserProfile.objects.get(user=user)
        profile.role = role
        profile.save()

        return redirect('login')

    return render(request, 'auth/register.html')


# ---------- LOGIN ----------

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # seller redirect
            profile = user.userprofile
            if profile.role == "seller":
                return redirect("add_product")
            else:
                return redirect("products")

        return render(request, "auth/login.html", {
            "error": "Invalid credentials"
        })

    return render(request, "auth/login.html")



# ---------- ADD PRODUCT (SELLER ONLY) ----------
@login_required
def add_product(request):
    profile = UserProfile.objects.get(user=request.user)

    if profile.role != 'seller':
        return redirect('products')

    if request.method == 'POST':
        Product.objects.create(
            seller=request.user,
            name=request.POST['name'],
            description=request.POST['description'],
            price=request.POST['price'],
            stock=request.POST['stock']
        )
        return redirect('products')

    return render(request, 'products/add.html')

# ---------- ADD TO CART ----------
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


# ---------- VIEW CART ----------
@login_required
def cart(request):
    items = CartItem.objects.filter(user=request.user)

    total = sum(item.total_price() for item in items)

    return render(request, 'orders/cart.html', {
        'items': items,
        'total': total
    })