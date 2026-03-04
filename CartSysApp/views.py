from urllib import request
from django.shortcuts import redirect, render
from django.views import View

class CartView(View): 

    template_name = 'cart/index.html' 

    def get(self, request): 

        # Simulated database for products 
        products = {} 
        products[121] = {'name': 'Tv samsung', 'price': '1000'} 
        products[11] = {'name': 'Iphone', 'price': '2000'} 

        # Get cart products from session 
        cart_products = {} 
        cart_product_data = request.session.get('cart_product_data', {}) 

 
        for key, product in products.items(): 
            if str(key) in cart_product_data.keys(): 
                cart_products[key] = product 


        # Prepare data for the view 
        view_data = { 

            'title': 'Cart - Online Store', 
            'subtitle': 'Shopping Cart', 
            'products': products, 
            'cart_products': cart_products 
        } 

        return render(request, self.template_name, view_data) 

 

    def post(self, request, product_id): 

        # Get cart products from session and add the new product 
        cart_product_data = request.session.get('cart_product_data', {}) 
        cart_product_data[product_id] = product_id 
        request.session['cart_product_data'] = cart_product_data 

        return redirect('cart_index') 


class CartRemoveAllView(View): 

    def post(self, request): 

        # Remove all products from cart in session 
        if 'cart_product_data' in request.session: 
            del request.session['cart_product_data'] 
            
        return redirect('cart_index')