from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    # صفحه اصلی الان صفحه خوش آمدگویی است
    path('', views.welcome_view, name='welcome'), 
    
    # صفحه ماشین حساب به این آدرس منتقل شد
    path('calculator/', views.calculator_view, name='home'),
]
