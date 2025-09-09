from django.shortcuts import render,redirect,get_object_or_404
from .models import Product,Activitylog

def home(request):
    return render(request,'home.html')


def get_products(request):
    products = Product.objects.all()
    return render(request,'list.html',{'products':products})


def add(request):
    if request.method=='POST':
        title = request.POST.get('title')
        desc = request.POST.get('description')
        price = request.POST.get('price')
        Product.objects.create(title=title,description=desc,price=price)
        Activitylog.objects.create(user="you",activity="added the ",title=f'{title}')
        return redirect('get')
    return render(request,'add.html')

def delete(request,id):
    product = get_object_or_404(Product,id=id)
    product.delete()
    Activitylog.objects.create(user="you",activity="deleted the ",title=f'{product.title}')
    return redirect("get")


def update(request,id):
    product = get_object_or_404(Product,id=id)
    if request.method == "POST":
        product.title=request.POST.get('title')
        product.description=request.POST.get('description')
        product.price=request.POST.get('price')
        product.save()
        Activitylog.objects.create(user="you",activity="updated the",title=f'{product.title}')
        return redirect('get')
    return render(request, 'add.html')

def get_by_id(request,id):
    product = get_object_or_404(Product,id=id)
    return render(request,'get_by_id.html',{"product":product})

def get_activities(request):
    activitylogs= Activitylog.objects.all()
    return render(request,'activities.html',{"activitylogs":activitylogs})