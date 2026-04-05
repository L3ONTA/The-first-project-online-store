from django.shortcuts import HttpResponse, render, redirect
from .models import Item, ShoppingCartItem
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm


def items_list(request):
    if request.method == 'POST':
        product_id = request.POST.get("cart-button")
        item = Item.objects.get(id=product_id)
        cart_item = ShoppingCartItem(user=request.user, item=item)
        cart_item.save()
    else:
        products = Item.objects.all()
        return render(request, "main.html", {"products": products})


def item_detail(request, item_id):
    product = Item.objects.get(id=item_id)
    return render(request, 'product.html', {'product': product})


@login_required(login_url='/login/')
def cart(request):
    cart_items = ShoppingCartItem.objects.filter(user=request.user)
    total_price = sum(item.item.price * item.quantity for item in cart_items)
    if request.method == 'POST':
        cart_item_id = request.POST.get('cart_item_id')
        action = request.POST.get('action')

        cart_item = ShoppingCartItem.objects.get(id=cart_item_id)

        if action == 'increase':
            cart_item.quantity += 1
        elif action == 'decrease' and cart_item.quantity > 1:
            cart_item.quantity -= 1

        cart_item.save()
        return redirect('cart')

    return render(request, "shopping_cart.html", {'cart_items': cart_items, "total_price": total_price})


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('items')

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = CustomUserCreationForm()

    return render(request,'accounts/register.html', {'form': form})



