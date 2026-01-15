from django.shortcuts import render,redirect,get_object_or_404
from .models import CoffeeType,Order,User,Destination
from datetime import date, timedelta
from decimal import Decimal

# Create your views here.

def home_page(request):
    return render(request, 'home.html')

def about_page(request):
    return render(request, 'about.html')

def contact_page(request):
    return render(request, 'contact.html')

def products_page(request):
    coffees=CoffeeType.objects.all()
    return render(request, 'products.html', {'coffees':coffees})


def order_coffee(request, coffee_id):
    coffee = CoffeeType.objects.get(pk=coffee_id)
    destinations = Destination.objects.all()

    if request.method == "POST":
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        quantity_kg = Decimal(request.POST.get('quantity_kg'))
        destination_id = request.POST.get('destination_id')

        user = User.objects.filter(email=email).first()
        if not user:
         user = User.objects.create(
            email=email, 
            full_name=full_name, 
            phone=phone, 
            country='Unknown'
            )

     
        destination = Destination.objects.get(pk=destination_id)

       
        total_price = coffee.price_per_kg * quantity_kg

        
        Order.objects.create(
            user=user,
            coffee=coffee,
            destination=destination,
            quantity_kg=int(quantity_kg),
            total_price=total_price
        )

        return redirect('/') 

    return render(request, "order.html", {'coffee': coffee, 'destinations': destinations})
def all_orders(request):
    orders = Order.objects.all().order_by('-order_date')
    return render(request, 'placedOrders.html', {'orders': orders})