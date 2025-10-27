from django.shortcuts import render,HttpResponse,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Customuser,Product,Store

# Create your views here.

def index(request):
    all_products = Product.objects.all()
    context = {'products':all_products}
    return render(request,'app/products.html',context)




def user_register(request):
    if request.method == 'POST':
        fname = request.POST['fname']
        lname = request.POST['lname']
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        phone = request.POST['phone']
        address = request.POST['address']
        is_seller  = request.POST['seller']

        user = Customuser(first_name=fname,last_name=lname,username=username,email=email,phone=phone,address=address,is_seller=is_seller)
        user.set_password(password)
        try:
            user.save()
        except Exception as e:
            print(e)
            messages.add_message(request,messages.INFO,"User cannot be registered")
            return redirect('user_register')
        return redirect('user_login')
    return render(request,'app/register.html')






def user_login(request):
    if request.method == 'POST':
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            request.session['user_id'] = user.id 
            request.session["fname"] = (user.first_name).capitalize()
            if user.is_seller:
                request.session["is_seller"] = True
                return redirect('seller_dashboard')
            else:
                return redirect('index')
        else:
            messages.add_message(request,messages.INFO,"INVALID Credentials try login again !!!")
            return redirect("user_login")
            
    return render(request,'app/login.html')





@login_required(login_url="user_login")
def seller_dashboard(request):
    user = request.session["fname"]
    user_id = request.session['user_id'] 
    is_seller  = request.session.get('is_seller',False)
    if request.method == 'GET' and is_seller:
        stores = Store.objects.filter(owner = user_id)
        context = {
            'stores' : stores,
            'user' : user
        }
        return render(request,'app/seller-dashboard.html',context)
    if request.method == 'POST':
        store_name = request.POST['store-name']
        owner = Customuser.objects.get(id = user_id)
        obj = Store(store_name = store_name,owner = owner)                           #filter nhi chlra h
        try:
            obj.save()
        except:
            messages.add_message(request,messages.INFO,'Store cannot be created')
            return redirect("new_store")
        return redirect('seller_dashboard')



@login_required(login_url="user_login")
def new_store(request):
    return render(request,'app/new-store.html')





def store(request,store_id):
    request.session['store_id'] = store_id
    store = Store.objects.get(id = store_id)
    obj = Product.objects.filter(store_id  = store_id)
    context = {
        'products' : obj,
        'store' : store
    }
    return render(request,'app/store.html',context)





def add_products(request):
    store_id = request.session['store_id'] 
    if request.method == "POST":
        title = request.POST['title']
        description = request.POST['description']
        product_img = request.FILES["image"]
        print(title,description,product_img)
        obj = Product(title=title,description=description,product_img=product_img,store_id=store_id)
        try:
            obj.save()
        except:
            messages.add_message(request,messages.INFO,'Product might already exist')
            return redirect("add_products")
        return redirect(f'store/{store_id}')
    return render(request,'app/add_products.html')


def delete_product(request,product_id):
    store_id = request.session['store_id'] 
    store = Store.objects.get(id = store_id)
    obj = Product.objects.filter(store_id  = store_id)
    context = {
        'products' : obj,
        'store' : store
    }
    obj =  Product.objects.get(id = product_id)
    try:
        obj.delete()
        messages.add_message(request,messages.INFO,'Product deleted successfully')
    except Exception:
        messages.add_message(request,messages.INFO,'Product is not deleted')
    return render(request,'app/store.html',context)


def delete_store(request,store_id):
    user = request.session["fname"]
    print("-------------1-------------")
    user_id = request.session['user_id'] 
    print("----------2------------")
    obj = Store.objects.get(id = store_id)
    print("---------3-------------")

    stores = Store.objects.filter(owner = user_id)
    print("----------4------------")

    context = {
        'stores' : stores,
        'user' : user
    }
    print("--------5--------------")
    try:
        obj.delete()
        messages.add_message(request,messages.INFO,'store deleted successfully')
    except Exception:
        messages.add_message(request,messages.INFO,'store is not deleted')
    return render(request,'app/seller-dashboard.html',context)



def user_logout(request):
    logout(request)
    request.session.flush()
    return redirect("index")





