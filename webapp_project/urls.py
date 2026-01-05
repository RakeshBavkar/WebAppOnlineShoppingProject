from django.contrib import admin
from django.urls import path
from webapp import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.signup_page, name='home'),
    path('signup/', views.signup_page, name="signup_page"),
    path('login/', views.login_page, name="login_page"),
    path('dashboard/', views.dashboard, name="dashboard_page"),
    path('order/', views.order_page, name="order_page"),
    path('items/', views.item_list_page, name="item_list_page"),
    path('logout/', views.logout_page, name="logout_page"),
    path('edit_list_item/<int:id>/', views.edit_list_item, name='edit_list_item_page'),
    path('delete_item/<int:ids>/', views.delete_item, name='delete_item_page'),
    
    path('admin-login/', views.admin_login_page, name='admin_login'),
    path('admin-logout/', views.admin_logout, name='admin_logout'),
    
    path('panel/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('panel/users/', views.admin_users, name='admin_users'),
    path('panel/users/<int:user_id>/orders/', views.admin_user_orders, name='admin_user_orders'),
    path('panel/users/<int:user_id>/download/', views.download_orders_excel, name='download_orders_excel'),
    path("approve-order/<int:id>/", views.approve_order, name="approve_order"),
    path("reject-order/<int:id>/", views.reject_order, name="reject_order"),
]
