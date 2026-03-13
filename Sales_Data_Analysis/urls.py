from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('user/', include('normal_signup_page.urls')), 
     
# ]



urlpatterns = [
   
    path('admin/', admin.site.urls),                # <-- admin first
    path('', include('normal_signup_page.urls')), 
    path("payments/", include("payments.urls")), # your app URLs
    
]



urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
urlpatterns += static(settings.STATIC_URL, document_root=settings.BASE_DIR / 'static')

