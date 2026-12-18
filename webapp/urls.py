from django.urls import path
from . import views

urlpatterns = [
    path('', views.Index, name='home'),
    path('Contactdata/',views.Contactdata,name="Contactdata"),   
    path('about/', views.About, name='about'),
    path('gallery/', views.Gallery, name='gallery'),
    path('events/', views.Events, name='events'),
    path('contact/', views.contact, name='contact'),
    path('donate/', views.donate, name='donate'),
    path('login/',views.login, name='login'),
    path('register/',views.register,name='register'),
    path('DonateData/',views.DonateData, name='DonateData'),
    path('RegisterData/',views.RegisterData, name='RegisterData'),
    path('QR/',views.QR,name='QR'),
    path('dashboard/',views.dashboard,name='dashboard'),
]