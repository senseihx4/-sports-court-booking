from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('courts', views.CourtViewSet)
router.register('users', views.UserViewSet)
router.register('blogs', views.BlogViewSet)
router.register('locations', views.LocationViewSet)

urlpatterns = [
    path('home/', views.members, name='members'),                 
    path('signup/', views.register_user, name='signup'),            
    path('register/', views.register_user, name='register_user'), 
    path('verify-otp/', views.verify_otp, name='verify_otp'), 
    path('login/', views.login_view, name='login'),
    path('login_user/', views.login_user, name='login_user'),
    path('home_page/', views.home, name='home_page'),
    path('edit_profile/', views.edit_profile, name='edit_profile'),
    path('create_blog/', views.create_blog, name='create_blog'),
    path('create_blog_view/', views.create_blog_view, name='create_blog_view'),
    path('reset_password/', views.reset_password, name='reset_password'), 
    path('all_blogs/', views.all_blogs, name='all_blogs'),
    path('update_blogs/<int:blog_id>/', views.update_blogs, name='update_blogs'),
    path('delete_blog/<int:blog_id>/', views.delete_blog, name='delete_blog'),
    path('courts/', views.courts, name='courts'),
    path('courts_list/', views.courts_list, name='courts_list'),
    path('courts_list/<int:location_id>/', views.courts_list, name='courts_list_by_location'),
    
    
    path('book_court/<int:court_id>/', views.book_court, name='book_court'),
    path('edit_court/<int:court_id>/', views.edit_court, name='edit_court'),
    path('update_profile/', views.update_profile, name='update_profile'),
    path('user_list/', views.user_list, name='user_list'),
    path('edit_user/<int:user_id>/', views.edit_user, name='edit_user'),
    path('location/', views.location, name='location'),
    path('location_list/', views.location_list, name='location_list'),
    path('password_reset/', auth_views.PasswordResetView.as_view(template_name='password_reset.html') , name='password_reset'),
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(template_name='password_reset_done.html') , name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='reset_your_password.html'), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(template_name='password_reset_complete.html'), name='password_reset_complete'),
]

urlpatterns += router.urls