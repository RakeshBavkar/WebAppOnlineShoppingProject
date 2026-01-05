from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import CustomUser, OrderDetail
from decimal import Decimal
import xlwt
from django.http import HttpResponse
from datetime import datetime

def signup_page(request):
    if request.method == "POST":
        fullName = request.POST.get('fullName')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirmPassword = request.POST.get('confirmPassword')
        phone = request.POST.get('phone')

        if password != confirmPassword:
            messages.error(request, "Passwords do not match!")
            return redirect('signup_page')

        if CustomUser.objects.filter(username=email).exists():
            messages.error(request, "Email already registered!")
            return redirect('signup_page')

        user = CustomUser.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=fullName,
            phone_no=phone
        )
        messages.success(request, "Signup successful! Please login.")
        return redirect('login_page')

    return render(request, 'webapp/signup.html')

def login_page(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(username=email, password=password)
        if user:
            login(request, user)
            return redirect('dashboard_page')
        else:
            messages.error(request, "Invalid credentials!")
            return redirect('login_page')
    return render(request, 'webapp/login.html')

def logout_page(request):
    logout(request)
    return redirect('login_page')

def dashboard(request):
    return render(request, 'webapp/dashboard.html')

def order_page(request):
    if request.method == "POST":
        item_name = request.POST.get('item_name')
        quantity = request.POST.get('quantity')
        rate = request.POST.get('rate')
        total = (int(quantity) * int(rate))
        
        if item_name and quantity and rate:
            OrderDetail.objects.create(
                user=request.user,
                item_name=item_name,
                quantity=int(quantity),
                rate=float(rate),
                total=total
            )
            messages.success(request, "Order added successfully!")
            return redirect('order_page')
        else:
            messages.error(request, "Please fill all fields!")

    orders = OrderDetail.objects.filter(user=request.user)
    return render(request, 'webapp/order.html', {'orders': orders})



@login_required
def item_list_page(request):
    orders = OrderDetail.objects.filter(user=request.user)
    return render(request, "webapp/item_list.html", {"orders": orders})

def edit_list_item(request, id):
    order = OrderDetail.objects.get(id=id)

    if request.method == "POST":
        order.item_name = request.POST.get("item_name")
        order.quantity = int(request.POST.get("quantity"))
        order.rate = Decimal(request.POST.get("rate"))   
        order.save()

        return redirect("item_list_page")

    context = {"order": order}
    return render(request, "webapp/edit_list_item.html", context)

def delete_item(request,ids):
    order = OrderDetail.objects.get(id=ids)
    order.delete()
    return redirect("item_list_page")

def admin_login_page(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = authenticate(username=email, password=password)

        if user and user.is_staff:
            login(request, user)
            return redirect("admin_dashboard")
        else:
            messages.error(request, "Invalid admin credentials")

    return render(request, "webapp/admin_login.html")


@login_required
def admin_dashboard(request):
    if not request.user.is_staff:
        return redirect("admin_login")

    return render(request, "webapp/admin_dashboard.html")



@login_required
def approve_order(request, id):
    if request.user.is_staff:
        order = OrderDetail.objects.get(id=id)
        order.status = "approved"
        order.save()
    return redirect("admin_dashboard")


@login_required
def reject_order(request, id):
    if request.user.is_staff:
        order = OrderDetail.objects.get(id=id)
        order.status = "rejected"
        order.save()
    return redirect("admin_dashboard")

@login_required
def admin_users(request):
    if not request.user.is_staff:
        return redirect("admin_login")

    users = CustomUser.objects.filter(is_staff=False)
    return render(request, "webapp/admin_users.html", {"users": users})
@login_required
def admin_user_orders(request, user_id):
    if not request.user.is_staff:
        return redirect("admin_login")

    user = CustomUser.objects.get(id=user_id)
    orders = OrderDetail.objects.filter(user=user)

    return render(request, "webapp/admin_user_orders.html", {
        "user_obj": user,
        "orders": orders
    })

@login_required
def download_orders_excel(request, user_id):
    if not request.user.is_staff:
        return redirect("admin_login")

    user = CustomUser.objects.get(id=user_id)
    orders = OrderDetail.objects.filter(user=user)

    response = HttpResponse(content_type='application/ms-excel')
    response['Content-Disposition'] = f'attachment; filename="{user.first_name}_orders.xls"'

    wb = xlwt.Workbook(encoding='utf-8')
    ws = wb.add_sheet('Orders')

    font_style = xlwt.XFStyle()
    font_style.font.bold = True

    columns = ['Item', 'Quantity', 'Rate', 'Total', 'Status']

    for col_num in range(len(columns)):
        ws.write(0, col_num, columns[col_num], font_style)

    font_style = xlwt.XFStyle()

    row_num = 0
    for order in orders:
        row_num += 1
        ws.write(row_num, 0, order.item_name, font_style)
        ws.write(row_num, 1, order.quantity, font_style)
        ws.write(row_num, 2, float(order.rate), font_style)
        ws.write(row_num, 3, float(order.total), font_style)
        ws.write(row_num, 4, order.status, font_style)

    wb.save(response)
    return response

def admin_logout(request):
    logout(request)
    return redirect("admin_login")

