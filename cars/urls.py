from django.urls import path
from . import views

urlpatterns = [
      path('', views.index, name='index'),    
          path('about/', views.about, name='about'),    
     
      path('register/', views.register, name='register'),
      path('login/', views.user_login, name='login'),
      path('lost/', views.lost, name='lost'),
     path('lost_list/', views.lost_list, name='lost_list'),
      path('lost/<int:pk>/', views.lost_detail, name='lost_detail'),  # ✅ detail view
     
      #new data
      path('lost/<int:pk>/update/', views.update_lost_car, name='update_lost_car'),
      path('lost/<int:pk>/delete/', views.delete_lost_car, name='delete_lost_car'),
   
path('user_panel/', views.user_panel, name='user_panel'),
path('lost/<int:pk>/update/', views.update_lost_car, name='update_lost_car'),
          ]
