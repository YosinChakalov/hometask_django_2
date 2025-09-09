from django.urls import path,include
from .views import get_products,home,add,delete,update,get_by_id,get_activities

urlpatterns = [
    path('get/',get_products, name='get'),
    path('home/',home,name='home'),
    path('add/',add,name='add'),
    path('delete/<int:id>',delete,name='delete'),
    path('update/<int:id>',update,name='update'),
    path('get/<int:id>',get_by_id,name='get_id'),
    path('activity/',get_activities,name='activities'),
]