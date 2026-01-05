from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, OrderDetail


class CustomUserAdmin(UserAdmin):
    model = CustomUser
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('phone_no',)}),
    )


@admin.register(OrderDetail)
class OrderDetailAdmin(admin.ModelAdmin):
    list_display = ('item_name', 'user', 'quantity', 'rate', 'total', 'status')
    list_filter = ('status',)
    list_editable = ('status',)
    search_fields = ('item_name', 'user__username')
