from django.contrib import admin
from django.urls import path,include
from . import views


from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    
    #homepage-urls
    path('',views.home,name="home"),
    
    
    #productpage-url
    path('products/',views.products_page,name="products"),
    
    #categorypage-url
    path('category/',views.category_page,name="category"),
    
    
    #category_products
    path('category_products/<str:name>',views.category_products,name="category_products"),
    
    
    #buy_product
    path('buy_products/<int:id>',views.buy_products,name="buy_products"),
    
    #cart_product
    path('cart_products/<int:id>',views.cart_products,name="cart_products"),
    
    
    #order_page
    path('order_page/<int:id>',views.order_page,name="order"),
    
   path('placeorder/<int:id>/', views.place_order, name='place_order_page'),   # buy 1 item
   path('placeorder/', views.place_all_orders, name='place_all_orders'),       # buy all items
    
    #cart_page
    path('cart_page/<str:name>',views.cart_page,name="cart"),
    
    
    #myorder
    path('myorder/',views.my_order,name="morder"),
    
    
    #mycart
    path('mycart/',views.my_cart,name="mcart"),
    
    
    #ordercancel
    path('order_cancel/<int:id>',views.cancel_order,name="cancel"),
    
    
     #ordercancel
    path('cart_cancel/<int:id>',views.cancel_cart,name="cart_cancel"),
    
    
    
    
    
    
    
    
    #user login logout register
    
    
    path('register_user/',views.register_user,name="register"),
    
    
    #user login
    
    path('login_user/',views.login_user,name="login"),
    
    
    #user logout
    
    path('logout_user/',views.logout_user,name="logout")
    
    
    
]
urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)