"""
URL configuration for CartSys project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path

from CartSysApp.views import CartView
from CartSysApp.views import CartRemoveAllView
#from CartSysApp.views import AboutPageView
#from CartSysApp.views import ProductIndexView
#from CartSysApp.views import ProductCreateView
#from CartSysApp.views import ProductCreateSuccessView

urlpatterns = [ 

    path('', CartView.as_view(), name='home'),
    path('cart/', CartView.as_view(), name='cart_index'), 
    path('cart/add/<str:product_id>', CartView.as_view(), name='cart_add'), 
    path('cart/removeAll', CartRemoveAllView.as_view(), name='cart_removeAll'), 
    #path('about/', AboutPageView.as_view(), name='about'), 
    #path('products/', ProductIndexView.as_view(), name='index'), 
    #path('products/create', ProductCreateView.as_view(), name='form'), 
    #path('products/product-created', ProductCreateSuccessView.as_view(), name='product-created'), 

] 
