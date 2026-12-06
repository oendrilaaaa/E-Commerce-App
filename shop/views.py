from django.shortcuts import render
from django.http import HttpResponse
from .models import Product, Contact, Orders, OrderUpdate
from math import ceil
from django.core import signing

def index(request):

   allProds=[]
   prodcat = Product.objects.values('category','id')
   cats = {items['category'] for items in prodcat}
   for cat in cats:
       products = Product.objects.filter(category = cat)
       n = len(products)
       nSlides = ceil(n/4)
       allProds.append([products, range(nSlides), nSlides])

   params = {'allProds':allProds}

   return render(request,'myshop/index.html',params)

   
def about(request):
    return render(request, 'myshop/about.html')

def contactUs(request):
    if request.method =='POST':
        name = request.POST.get('name','')
        email = request.POST.get('email','')
        phone = request.POST.get('phone','')
        description = request.POST.get('desc','')
        contact = Contact(name=name, email=email, phone=phone, desc=description)
        contact.save()
        
    return render(request, 'myshop/contact.html')


def tracker(request):
    msg = ""
    update=[]
    order = None
    token =""
    if request.method =='POST':
        order_id = request.POST.get('order_id','').strip()
        email = request.POST.get('email','').strip()
        if order_id.isdecimal():
            order = Orders.objects.filter(order_id=order_id, email__iexact=email).first()
            if order:
                msg = "Order found: " + order.name
                update = OrderUpdate.objects.filter(order_id = order.order_id).order_by('update_id')
                token = signing.dumps(order.order_id)
                
            else:
                msg = "Wrong order id or email"
    return render(request, 'myshop/tracker.html',{'msg':msg, 'update':update, 'order':order, 'token':token})


def search(request):
    return render(request, 'myshop/search.html')


def productView(request, myid):
    #fetch product by id 
    product = Product.objects.filter(id=myid)
    print(product)

    return render(request, 'myshop/prodview.html',{'prod':product[0]})

def checkout(request):
    if request.method =='POST':
        name = request.POST.get('name','')
        email = request.POST.get('email','')
        phone = request.POST.get('phone','')
        address = request.POST.get('address1','')+" "+request.POST.get('address2','')
        state = request.POST.get('state','')
        city = request.POST.get('city','')
        zip_code = request.POST.get('zip_code','')
        items_json = request.POST.get('itemsJson','')
        order = Orders(name=name, email= email, phone= phone, address= address, state= state, zip_code= zip_code, city = city, items_json= items_json)
        thank = True
        order.save()
        id = order.order_id
        update_order = OrderUpdate(order_id = order.order_id, update_desc = "Your order is placed")
        update_order.save()

        return render(request, 'myshop/checkout.html', {'thank':thank, 'id':id})
    return render(request, 'myshop/checkout.html')