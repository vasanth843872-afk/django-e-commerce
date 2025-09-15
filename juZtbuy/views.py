from django.shortcuts import render,redirect,get_object_or_404
from .models import *
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .forms import *
from django.contrib import messages
from django.contrib.auth import login,authenticate,logout
from django.contrib.auth.decorators import login_required


   # HOME PAGE

def home(request):
    return render(request,'home.html')


    #products page 

def products_page(request):
    product=Products.objects.all()
    return render(request,'products.html',{'product':product})

    #category page
def category_page(request):
    category=Category.objects.all()
    return render(request,'category.html',{'category':category})



    #category products
def category_products(request,name):
    name=Category.objects.get(name=name)
    product=Products.objects.filter(cat__name=name)
    return render(request,'category_products.html',{'product':product,'name':name})


    #buy_products
def buy_products(request, id):
    product = Products.objects.get(id=id)

    if request.method == "POST":
        quantity = int(request.POST.get("quantity"))
        address = request.POST.get("address")
        phone = request.POST.get("phone")

        order.objects.create(
            user=request.user,
            product=product,
            quantity=quantity,
            offer_price=product.offer_price * quantity,  # total price
            address=address,
            phone=phone
        )

        return redirect("morder")  # redirect to My Orders page

    return render(request, 'buy_products.html', {'product': product})

#buy_products
def cart_products(request,id):
    product=Products.objects.get(id=id)
    
    cart.objects.create(
           
            product=product,
            user=request.user,
           
            original_price=product.original_price,
            
        )
    return redirect("mcart")
    
    
    #order
from django.contrib.auth.decorators import login_required
from .models import Products, order

@login_required
def order_page(request, id):
    if request.method == "POST":
        product = Products.objects.get(id=id)  
        user = request.user  
        address =""
        quantity = int(request.POST.get("quantity"))
        phone = 1
        price=int(product.offer_price)
        
        order.objects.create(
            user=user,
            product=product,
            quantity=quantity,
            original_price= price * quantity,  
            address=address,
            phone=phone
        )
        return redirect("morder")  
    else:
        return redirect("sjh")  

    



@login_required
def cart_page(request,name):
    if request.method=="POST":
        product=Products.objects.get(name=name)
        user=User.objects.get(username=request.user)
        address=""
        quantity=request.POST.get("quantity")
        phone=1
        
        cart.objects.create(
            user=user,
            product=product,
            quantity=quantity,
            address=address,
            phone=phone
        )
        return redirect("mcart")
    else:
        return redirect("sjh")
    
    
    #my-order page
    
def my_order(request):
    orders=order.objects.all()
    return render(request,"myorder.html",{'orders':orders})


#my-cart page
def my_cart(request):
    orders=cart.objects.all()
    return render(request,'mycart.html',{'orders':orders})

    #order cancelation
def cancel_order(request,id):
    cancel=order.objects.get(id=id)
    cancel.delete()
    return redirect("morder")



 #cart_remove
def cancel_cart(request,id):
    cancel=cart.objects.get(id=id)
    cancel.delete()
    return redirect("mcart")


# user login register logout



    #register

def register_user(request):
    if request.method=="POST":
        form=CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
        
    else:
        
        form=CustomUserCreationForm()
    
    return render(request,'register.html',{'form':form})




#login

def login_user(request):
    if request.method=="POST":
        name=request.POST.get("username")
        password=request.POST.get("password")
        
        user=authenticate(username=name,password=password)
        
        if user is not None:
            login(request,user)
            return redirect("products")
        else:
            messages.error(request,"invalid Username or password")
        
        
    
    return render(request,'login.html')
    
    
    #logout
@login_required 
def logout_user(request):
    logout(request)
    return redirect("products")


#place order

@login_required
def place_order(request):
    cart_item = cart.objects.all  # note: your model is lowercase 'cart'

    # Create order
    
    order.objects.create(
        user=request.user,
        product=cart_item.product,
        quantity=cart_item.quantity,
        original_price=cart_item.product.offer_price * cart_item.quantity,  # use offer_price if you want
        address="Temp",  # ⚠️ later we’ll take from form
        phone=0          # ⚠️ later we’ll take from form
        )

    cart_item.delete()  # remove from cart

    return redirect('morder')  # go to My Order


@login_required
def place_order_page(request):
    
    if request.method == "POST":
        cart_item=cart.objects.all()
        address = request.POST.get("address")
        phone = request.POST.get("phone")
        user=request.user

        for item in cart_item:
            order.objects.create(
                user=user,
                product=item.product,
                quantity=item.quantity,  
                original_price=item.original_price * item.quantity,
                address=address,
                phone=phone
            )

        cart_item.delete() 
        return redirect("morder")  

    return render(request, "placeorder.html")



# 1. Buy 1 item from cart
def place_order(request, id):
    item = cart.objects.get(id=id)
    quant=int(request.POST.get('quantity'))
    print(quant)
    
    order.objects.create(
            user=request.user,
            product=item.product,
            quantity=quant,
            original_price=item.original_price * quant,
            phone=0
        )
    return redirect("morder")

    
   

# 2. Buy ALL items from cart
def place_all_orders(request):
    # Get all cart items for the current user
    cart_items = cart.objects.filter(user=request.user)
    
    for item in cart_items:
        quant = int(request.POST.get(f'quantity_{item.id}','1'))  # Assuming form fields are named quantity_<cart_id>
        
        # Create an order for each cart item
        order.objects.create(
            user=request.user,
            product=item.product,
            quantity=quant,
            original_price=item.original_price * quant,
            phone=0
        )
    
    # Optionally, you can clear the cart after placing orders
    cart_items.delete()
    
    return redirect('morder')