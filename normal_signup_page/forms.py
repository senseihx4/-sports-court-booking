from django import forms
from .models import User, Blog, Location, Court

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'phone_number', 'password',  'first_name', 'last_name']

class loginform(forms.Form):  
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)  
    

class EditProfileForm(forms.Form):
    profile_picture = forms.ImageField(required=False)
    first_name = forms.CharField(max_length=30, required=False)
    last_name = forms.CharField(max_length=30, required=False)
    date_of_birth = forms.DateField(required=False)
    age = forms.IntegerField(required=False)


class CreateBlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ['blog_title', 'blog_content','blog_image']


class EditUserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'phone_number', 'first_name', 'last_name', 'user_type', 'is_active', 'is_staff']


class LocationForm(forms.ModelForm):
    class Meta:
        model = Location
        fields = ['location_name', 'location_address', 'location_city', 'location_state', 'court_type']
        widgets = {
            'location_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Location Name'}),
            'location_address': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Location Address'}),
            'location_city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Location City'}),
            'location_state': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Location State'}),
            'logo': forms.FileInput(attrs={'class': 'form-control', 'placeholder': 'Location Logo'}),
            'courts': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Courts'}),
            'court_type': forms.Select(attrs={'class': 'form-control', 'placeholder': 'Court Type'}, choices=Location.COURT_TYPES),
        }
class CourtForm(forms.ModelForm):
    class Meta:
        model = Court
        fields = ['court_number', 'court_fee', 'court_image', 'tax_percentage', 'closing_time', 'opening_time', 'availability']
        widgets = {
            'court_number': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Court Number'}),
            'court_fee': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Court Fee'}),
            'court_image': forms.FileInput(attrs={'class': 'form-control', 'placeholder': 'Court Image'}),
            'tax_percentage': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Tax Percentage'}),
            'closing_time': forms.TimeInput(attrs={'class': 'form-control', 'placeholder': 'Closing Time'}),
            'opening_time': forms.TimeInput(attrs={'class': 'form-control', 'placeholder': 'Opening Time'}),
            'availability': forms.CheckboxInput(attrs={'class': 'form-control', 'placeholder': 'Availability'}),}