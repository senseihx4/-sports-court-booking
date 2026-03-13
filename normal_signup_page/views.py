from .models import User
from django.http import HttpResponse
from django.template import loader
from django.shortcuts import render, redirect, get_object_or_404
from .forms import loginform    
from .forms import UserForm
import random
import stripe
from django.conf import settings
from django.contrib import messages
from .forms import EditProfileForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import CreateBlogForm
from .forms import EditUserForm
from .models import Blog
from django.contrib.admin.views.decorators import staff_member_required
from .forms import LocationForm
from .models import Location
from .forms import CourtForm
from .models import Court
from payments.views import create_checkout
from rest_framework import viewsets
from .serializers import UserSerializer, BlogSerializer, LocationSerializer, CourtSerializer, BookedSlotSerializer
from rest_framework.permissions import IsAuthenticated, IsAdminUser



# signup page

def members(request):
    form = UserForm()
    return render(request, 'signup.html', {'form': form})

def register_user(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        
        phone = request.POST.get('phone_number')
        if User.objects.filter(phone_number=phone).exists():
             messages.error(request, 'Phone number already exists.')
             return render(request, 'signup.html', {'form': form})
        
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password']) 
            user.verification_token = str(random.randint(100000, 999999))
            user.is_verified = False
            user.save() 
            request.session['verify_email'] = user.email

            print("OTP:", user.verification_token)

            return redirect('verify_otp') 
                
    else:
        form = UserForm()
        
               
    return render(request, 'signup.html', {'form': form}) 
# login page

def login_view(request):
    form = loginform()
    return render(request, 'login.html', {'form': form})   

def login_user(request): 
    form = loginform()   
     
    if request.method == 'POST':
        form = loginform(request.POST)
    
            
        if form.is_valid():
            check_email = form.cleaned_data['email']
            check_password = form.cleaned_data['password']
            user = User.objects.filter(email=check_email).first()
            if not user:
                 messages.error(request, 'Email not registered.')
                 return redirect('login_user')
             
            if not user.check_password(check_password):
                messages.error(request, 'Invalid email or password.')
                return redirect('login_user')
            if user.user_type == 1:
                login(request, user)
                return redirect('/admin/')
            
            if  user.is_verified == True:
                login(request, user)
                return redirect('home_page')
            
            


                

            user.verification_token = str(random.randint(100000, 999999))
            user.is_verified = False
            user.save() 
            request.session['verify_email'] = user.email
            print("OTP:", user.verification_token)
            return redirect('verify_otp')
                        
        else:
         form = loginform()
    return render(request, 'login.html', {'form': form})
    
 # otp view
 
      
    
def verify_otp(request):
    email = request.session.get('verify_email')

    if not email:
        return HttpResponse("Session expired. Please signup again.")

    user = User.objects.filter(email=email).first()

    if not user:
        return HttpResponse("User not found.")

    if request.method == "POST":
        entered_otp = request.POST.get('otp')

        if entered_otp == user.verification_token:
            user.is_verified= True
            user.verification_token = None
            user.save()
            login(request, user)

            return redirect('edit_profile')

        else:
            return HttpResponse("Invalid OTP")

    return render(request, "otp.html")

@login_required
def home(request):
    blogs = Blog.objects.select_related('user').order_by('-created_at')
    locations = Location.objects.all().order_by('location_name')
    return render(request, 'home_page.html', {'blogs': blogs, 'locations': locations})



def reset_password(request):
    return render(request, 'password_reset.html')




def edit_profile(request):
    form = EditProfileForm()
    return render(request, 'edit_profile.html', {'form': form})

@login_required
def update_profile(request):
        if not request.user.is_authenticated:
         return redirect('login')
        if request.method == 'POST':
            form = EditProfileForm(request.POST, request.FILES)
            if form.is_valid():
                profile_picture = request.FILES.get('profile_picture')
                first_name = request.POST.get('first_name')
                last_name = request.POST.get('last_name')
                date_of_birth = request.POST.get('date_of_birth')
                age = request.POST.get('age')

                user = request.user
                if profile_picture:
                    user.profile_picture = profile_picture
                if first_name:
                    user.first_name = first_name
                if last_name:
                    user.last_name = last_name
                if date_of_birth:
                    user.date_of_birth = date_of_birth
                if age:
                    user.age = age

                user.save()
                
                return redirect('edit_profile')
            
@login_required
def create_blog(request):
    form = CreateBlogForm()
    return render(request, 'createblog.html', {'form': form})

@login_required
def create_blog_view(request):

    form = CreateBlogForm()

    if request.method == 'POST':
        form = CreateBlogForm(request.POST, request.FILES)

        if form.is_valid():

            blog_title = form.cleaned_data['blog_title']
            blog_content = form.cleaned_data['blog_content']
            blog_image = request.FILES.get('blog_image')

            Blog.objects.create(
                user=request.user,
                blog_title=blog_title,
                blog_content=blog_content,
                blog_image=blog_image
            )

            return redirect('home_page')

    return render(request, 'createblog.html', {'form': form})


def all_blogs(request):
    blogs = Blog.objects.select_related('user').order_by('-created_at')
    return render(request, 'home_page.html', {'blogs': blogs})


def update_blogs(request, blog_id):
    
    blog = get_object_or_404(Blog, id=blog_id)
    form = CreateBlogForm(request.POST or None, request.FILES or None, instance=blog)
    if form.is_valid():
        form.save()
        return redirect('home_page')
        
    return render(request, 'udate_blog.html', {'blog': blog, 'form': form})



def delete_blog(request, blog_id):

    blog = get_object_or_404(Blog, id=blog_id)
    blog.delete()
    return redirect('home_page')


@staff_member_required
def user_list(request):
    users = User.objects.all().order_by('user_type', 'email')
    return render(request, 'user_list.html', {'users': users})


@staff_member_required
def edit_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if request.method == 'POST':
        form = EditUserForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, f'User {user.email} updated successfully.')
            return redirect('user_list')
    else:
        form = EditUserForm(instance=user)
    return render(request, 'edit_user.html', {'form': form, 'user_obj': user})




def location(request):
    form = LocationForm()
    return render(request, 'location.html', {'form': form})

def location_list(request):
    locations = Location.objects.all().order_by('location_name')
    return render(request, 'location.html', {'locations': locations})           

def edit_location(request, location_id):
    location = get_object_or_404(Location, id=location_id)
    if request.method == 'POST':
        form = LocationForm(request.POST, instance=location)
        if form.is_valid():
            form.save()
            messages.success(request, f'Location {location.location_name} updated successfully.')
            return redirect('location_list')
    else:
        form = LocationForm(instance=location)
    return render(request, 'edit_location.html', {'form': form, 'location_obj': location})


def courts(request):
    form = CourtForm()
    return render(request, 'cort.html', {'form': form})

def courts_list(request, location_id=None):
    courts = Court.objects.all()
    if location_id is not None:
        courts = courts.filter(location_id=location_id)
    courts = courts.order_by('court_number')
    return render(request, 'cort.html', {'courts': courts, 'location_id': location_id})

ALL_SLOTS = [
    ('10-11', '10:00 - 11:00'),
    ('11-12', '11:00 - 12:00'),
    ('12-13', '12:00 - 1:00'),
    ('13-14', '1:00 - 2:00'),
    ('14-15', '2:00 - 3:00'),
    ('15-16', '3:00 - 4:00'),
    ('16-17', '4:00 - 5:00'),
    ('17-18', '5:00 - 6:00'),
    ('18-19', '6:00 - 7:00'),
]

def book_court(request, court_id):
    from datetime import date
    from .models import BookedSlot

    court = get_object_or_404(Court, id=court_id)
    today = date.today()
    booked_slots = list(BookedSlot.objects.filter(court=court, date=today).values_list('slot', flat=True))

    if request.method == 'POST':
        slots = request.POST.getlist('slots')
        # filter out any already-booked slots
        slots = [s for s in slots if s not in booked_slots]
        if slots:
            num_slots = len(slots)
            subtotal = court.court_fee * num_slots
            tax = subtotal * court.tax_percentage / 100
            total = subtotal + tax

            request.session['booking_court_id'] = court_id
            request.session['booking_slots'] = slots
            request.session['booking_date'] = str(today)

            return create_checkout(request, total, court_id)

    return render(request, 'book_now.html', {
        'court': court,
        'all_slots': ALL_SLOTS,
        'booked_slots': booked_slots,
    })


def edit_court(request, court_id):
    court = get_object_or_404(Court, id=court_id)
    if request.method == 'POST':
        form = CourtForm(request.POST, instance=court)
        if form.is_valid():
            form.save()
            return redirect('courts_list')
    else:
        form = CourtForm(instance=court)
    return render(request, 'edit_court.html', {'form': form, 'court': court})

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdminUser] 


class BlogViewSet(viewsets.ModelViewSet):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    permission_classes = [IsAuthenticated]

class LocationViewSet(viewsets.ModelViewSet):
    queryset = Location.objects.all()
    serializer_class = LocationSerializer
    permission_classes = [IsAuthenticated]








class CourtViewSet(viewsets.ModelViewSet):
    queryset = Court.objects.all()
    serializer_class = CourtSerializer
    permission_classes = [IsAuthenticated]