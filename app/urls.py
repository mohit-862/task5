from django.urls import path
from .views import index,user_login,user_register,seller_dashboard,new_store,user_logout,store,add_products,delete_product,delete_store

urlpatterns = [
    path('',index,name = 'index'),
    path('login',user_login,name='user_login'),
    path('logout',user_logout,name="user_logout"),
    path('register',user_register,name = 'user_register'),
    path('seller-dashboard',seller_dashboard,name="seller_dashboard"),
    path('new-store',new_store,name="new_store"),
    path('store/<int:store_id>',store,name="store"),
    path('add_products',add_products,name="add_products"),
    path('delete_product/<int:product_id>',delete_product,name="delete_product"),
    path('delete_store/<int:store_id>',delete_store,name="delete_store"),
]   
