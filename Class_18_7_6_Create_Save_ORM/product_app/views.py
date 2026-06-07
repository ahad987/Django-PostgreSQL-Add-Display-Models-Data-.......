from django.shortcuts import render, redirect
from django.db.models import Q
from product_app.models import *

def home_page(request):

    data = ProductModel.objects.all()
    search_data = request.GET.get('search')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')

    if search_data:
        print("The search_data type: ", type(search_data))
        data = ProductModel.objects.filter(
            Q(name__icontains = search_data) |
            Q(category__icontains = search_data)
        )

    if min_price and max_price:
        data = ProductModel.objects.filter(price__range=(min_price, max_price))

    return render(request, 'home.html', {'data': data})

def product_page(request):
    data = ProductModel.objects.all()
    filter_data = request.GET.get('flt_option')

    if filter_data:
        data = ProductModel.objects.filter(status = filter_data)

    context = {
        'data': data,
        'filter_data': filter_data
    }

    return render(request, 'products.html', context)

def add_product_page(request):

    if request.method == 'POST':
        product_name = request.POST.get('product_name')
        category = request.POST.get('category')
        price = request.POST.get('price')
        quantity = request.POST.get('quantity')
        status = request.POST.get('status')
        image = request.FILES.get('image')

        product_info = ProductModel(
            name = product_name,
            category = category,
            price = price,
            qty = quantity,
            image = image,
            status = status
        )
        product_info.save()

        return redirect('product')

    return render(request, 'add-product.html')

def customer_page(request):

    data = CustomerModel.objects.all()

    context = {
        'data':data
    }

    return render(request, 'customer.html', )