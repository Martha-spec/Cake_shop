# from django.shortcuts import render, redirect
# from django.contrib.auth import authenticate, login, logout
# from django.contrib.auth.decorators import login_required
# from django.contrib import messages
# from .models import Cake, Order

# def landing_page(request):
#     cakes = Cake.objects.all()
#     return render(request, 'landing.html', {'cakes': cakes})

# def login_view(request):
#     if request.method == 'POST':
#         username = request.POST.get('username')
#         password = request.POST.get('password')

#         user = authenticate(request, username=username, password=password)
#         if user is not None:
#             login(request, user)
#             return redirect('dashboard')
#         else:
#             messages.error(request, 'Invalid username or password.')
#             return redirect('login')
#     return render(request, 'login.html')

# # @login_required
# def dashboard(request):
#     orders = Order.objects.select_related('cake', 'user').all()
#     return render(request, 'index.html', {'orders': orders})

# from django.shortcuts import render, redirect
# from django.contrib import messages
# from .models import Cake, Order

# def order_page(request):
#     cakes = Cake.objects.all()
#     if request.method == 'POST':
#         customer_name = request.POST['customer_name']
#         cake_type = request.POST['cake_type']
#         quantity = request.POST['quantity']
#         delivery_date = request.POST['delivery_date']

#         try:
#             cake = Cake.objects.get(name=cake_type)  # ✅ Changed here
#         except Cake.DoesNotExist:
#             messages.error(request, "That cake type doesn’t exist. Please choose a valid one.")
#             return redirect('order')

#         order = Order.objects.create(
#             customer_name=customer_name,
#             cake=cake,
#             quantity=quantity,
#             delivery_date=delivery_date,
#         )
#         messages.success(request, f"Order placed successfully for {quantity} {cake_type} cake(s)!")
#         return redirect('order')

#     return render(request, 'CAKE/order.html', {'cakes': cakes})


# # @login_required
# # def order_page(request):
# #     cakes = Cake.objects.all()
# #     if request.method == 'POST':
# #         cake_id = request.POST.get('cake')
# #         quantity = int(request.POST.get('quantity', 1))
# #         cake = Cake.objects.get(id=cake_id)
# #         total = cake.price * quantity
# #         Order.objects.create(user=request.user, cake=cake, quantity=quantity, total_price=total)
# #         messages.success(request, 'Order placed successfully!')
# #         return redirect('dashboard')

# #     return render(request, 'order.html', {'cakes': cakes})

# def logout_view(request):
#     logout(request)
#     return redirect('login')


from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Cake, Order
from .models import CakeOrder


# Landing page (shows all cakes)
def landing_page(request):
    cakes = Cake.objects.all()
    orders = CakeOrder.objects.all().order_by('-created_at') 
    return render(request, 'landing.html', {'cakes': cakes, 'orders' : orders})


# Login view
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
            return redirect('login')
    return render(request, 'login.html')


# Logout
def logout_view(request):
    logout(request)
    return redirect('login')



# @login_required
def dashboard(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'index.html', {'orders': orders})


# Order Page
# @login_required
def order_page(request):
    cakes = Cake.objects.all()
    
    if request.method == 'POST':
        cake_id = request.POST.get('cake_type')
        quantity = int(request.POST.get('quantity', 1))

        try:
            cake = Cake.objects.get(id=cake_id)
        except Cake.DoesNotExist:
            messages.error(request, "Invalid cake selected.")
            return redirect('order')

        total_price = cake.price * quantity

        Order.objects.create(
            user=request.user,
            cake=cake,
            quantity=quantity,
            total_price=total_price
        )

        messages.success(request, f"Successfully ordered {quantity} {cake.name} cake(s)!")
        return redirect('dashboard')

    return render(request, 'order.html', {'cakes': cakes})


def cake_list(request):
    orders = CakeOrder.objects.all().order_by('-created_at')
    return render(request, 'cake_list.html', {'orders': orders})


def place_order(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        cake = request.POST['cake']
        quantity = request.POST['quantity']
        notes = request.POST.get('notes', '')

        CakeOrder.objects.create(
            name=name,
            email=email,
            cake=cake,
            quantity=quantity,
            notes=notes
        )
        return redirect('cake_list')  # Redirect to orders table

    return render(request, 'order.html')
