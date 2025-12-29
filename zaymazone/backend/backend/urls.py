from django.contrib import admin
from django.urls import path, include
from . import views


urlpatterns = [
    # Home
    path('', views.home, name='home'),

    # Auth
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),

    # Apps
    path('products/', include('products.urls')),
    path('orders/', include('orders.urls')),

    # Admin
    path('admin/', admin.site.urls),

    path("users/", include("users.urls")),

    path('admin/', admin.site.urls),
    path('', include('users.urls')),
    path('products/', include('products.urls')),
    path('orders/', include('orders.urls')),  # ✅ REQUIRED

]
