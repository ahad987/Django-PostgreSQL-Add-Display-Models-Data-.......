from django.urls import path
from product_app.views import *

urlpatterns = [
    path('', home_page, name='home'),
    path('pro/', product_page, name='product'),
    path('ap/', add_product_page, name='add_product'),
    path('cus/', customer_page, name='customer'),
]