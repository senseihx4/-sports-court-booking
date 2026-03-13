from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from .managers import CustomUserManager
from django.conf import settings


class User(AbstractBaseUser, PermissionsMixin):


    USER_TYPES = (
        (1, 'SuperAdmin'),
        (2, 'Admin'),
        (3, 'User'),
    )

    user_type = models.PositiveSmallIntegerField(
    choices=USER_TYPES,
    default=2
    ) 
    username = models.CharField(max_length=100, null=True, blank=True)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(unique=True, max_length=15, null=True, blank=True)

    verification_token = models.CharField(max_length=100, null=True, blank=True)
    age = models.IntegerField(null=True, blank=True)
    
    first_name = models.CharField(max_length=100, null=True, blank=True)
    last_name = models.CharField(max_length=100, null=True, blank=True)
    dateof_birth = models.DateField(null=True, blank=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', null=True, blank=True)

    is_verified = models.BooleanField(default=False)


      
    is_active = models.BooleanField(default=True)
     
    is_staff = models.BooleanField(default=False)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.email

class Blog(models.Model):

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    blog_title = models.CharField(max_length=100)
    blog_content = models.TextField() 
    blog_image = models.ImageField(upload_to='profile_pics/', null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.blog_title

class Location(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    location_name = models.CharField(max_length=100)
    location_address = models.TextField()
    location_city = models.CharField(max_length=100)
    location_state = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='profile_pics/', null=True, blank=True)
    courts=models.IntegerField(default=0)
    COURT_TYPES = (
        (1, 'Tennis'),
        (2, 'Cricket'),
        (3, 'Football'),
        (4, 'Basketball'),
        (5, 'Volleyball'),
        (6, 'Baseball'),
        (7, 'Softball'),
        (8, 'Hockey'),
        (9, 'Golf'),
        (10, 'Golf'),
    )
    court_type = models.PositiveSmallIntegerField(
    choices=COURT_TYPES,
    default=1
    )

  
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.location_name

class Court(models.Model):
    location = models.ForeignKey(Location, on_delete=models.CASCADE)
    court_number = models.IntegerField(default=0)
    court_fee = models.IntegerField(default=0)
    court_image = models.ImageField(upload_to='profile_pics/', null=True, blank=True)
    tax_percentage = models.IntegerField(default=0)
    closing_time = models.TimeField(null=True, blank=True)
    opening_time = models.TimeField(null=True, blank=True)
    availability = models.BooleanField(default=True)

    def __str__(self):
        return str(self.court_number)


class BookedSlot(models.Model):
    court = models.ForeignKey(Court, on_delete=models.CASCADE)
    date = models.DateField()
    slot = models.CharField(max_length=10)  

    class Meta:
        unique_together = ('court', 'date', 'slot')

    def __str__(self):
        return f"Court {self.court.court_number} - {self.date} - {self.slot}"
