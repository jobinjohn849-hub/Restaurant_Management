from django.urls import path
from .import views

urlpatterns =[
    path('',views.food_list,name='food_list'),
    path('add/',views.food_create,name='food_create'),
    path('<int:id>/',views.food_detail,name='food_detail'),
    path('foods/update/<int:id>/',views.food_update,name='food_update'),
    path('foods/delete/<int:id>/',views.food_delete,name='food_delete'),

]