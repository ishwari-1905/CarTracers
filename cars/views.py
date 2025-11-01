
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import RegisterForm, LoginForm
from .forms import LostCarForm
from .models import LostCar




def index(request):
    approved_cars = LostCar.objects.filter(is_approved=True)
    return render(request, 'cars/index.html', {'cars': approved_cars})


def about(request):
    return render(request, 'cars/about.html')


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lost')  
    else:
        form = RegisterForm()
    return render(request, 'cars/register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        form =  AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                
                messages.success(request, f"Welcome back, {user.username}!")

                return redirect('user_panel')
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid credentials.")
    else:
        form = AuthenticationForm()
     
    return render(request, 'cars/login.html', {'form': form})


@login_required
def lost(request):

    if request.method == 'POST':
        form = LostCarForm(request.POST, request.FILES)  # ✅ this is the form
        if form.is_valid():                              # ✅ form has is_valid()
            form.save()  
                                         # 💾 saves data to DB
            messages.success(request, '✅ Your lost car report has been submitted successfully!')
            return redirect('user_panel')
        # new data
        if form.is_valid():
            lost_car = form.save(commit=False)
            lost_car.owner_name = request.user.username
            lost_car.save()

    else:

         form = LostCarForm()  # ✅ initialize empty form
    return render(request, 'cars/lost.html', {'form': form})

# List of all approved lost cars

def lost_list(request):
    lost_cars = LostCar.objects.filter(is_approved=True).order_by('-missing_date')
    return render(request, 'cars/lost_list.html', {'lost_cars': lost_cars})
    

# Detail page for each lost car
def lost_detail(request, pk):
    lost_car = get_object_or_404(LostCar, pk=pk, is_approved=True)

    return render(request, 'cars/lost_detail.html', {'lost_car': lost_car})

# new data for the edit and delete option
def update_lost_car(request, pk):
    lost_car = get_object_or_404(LostCar, pk=pk,is_approved=True)

    if request.method == 'POST':
        lost_car.car_name = request.POST.get('car_name')
        lost_car.car_number = request.POST.get('car_number')
        lost_car.color = request.POST.get('color')
        lost_car.missing_date = request.POST.get('missing_date')
        lost_car.details = request.POST.get('details')
        lost_car.is_edit_requested = True  # mark for admin approval
        lost_car.save()
        return JsonResponse({'success': True})

    return JsonResponse({'success': False})


def delete_lost_car(request, pk):
    car = get_object_or_404(LostCar, pk=pk)
    if request.method == 'POST':
        car.is_delete_requested = True  # mark for admin approval
        car.save()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})


@login_required
def user_panel(request):
    user_cars = LostCar.objects.filter(owner_name=request.user.username)
    return render(request, 'cars/user_panel.html', {'user_cars': user_cars})
