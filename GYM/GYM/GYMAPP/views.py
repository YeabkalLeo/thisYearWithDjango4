from django.shortcuts import render, redirect

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Member, Payment, Attendance,Trainer
from django.contrib.auth.models import User

# Home/List views
def home(request):
    members = Member.objects.all()
    total_members = members.count()
    active_members = members.filter(is_active=True).count()
    
    context = {
        'members': members,
        'total_members': total_members,
        'active_members': active_members,
    }
    return render(request, 'gym/home.html', context)

def member_list(request):
    members = Member.objects.all()
    return render(request, 'gym/member_list.html', {'members': members})

def payment_list(request):
    payments = Payment.objects.all().order_by('-date')
    return render(request, 'gym/payment_list.html', {'payments': payments})

def attendance_list(request):
    attendances = Attendance.objects.all().order_by('-check_in')
    return render(request, 'gym/attendance_list.html', {'attendances': attendances})

# Member CRUD
def member_create(request):
    if request.method == 'POST':
        # Create user first
        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        user = User.objects.create_user(
            username=username,
            password=password,
            first_name=first_name,
            last_name=last_name,
            email=email
        )
        
        # Create member
        phone = request.POST.get('phone')
        expiry_date = request.POST.get('expiry_date')
        is_active = request.POST.get('is_active') == 'on'
        
        member = Member.objects.create(
            user=user,
            phone=phone,
            expiry_date=expiry_date,
            is_active=is_active
        )
        return redirect('member_list')
    
    return render(request, 'gym/member_form.html', {'form_type': 'create'})

def member_update(request, pk):
    member = get_object_or_404(Member, pk=pk)
    
    if request.method == 'POST':
        # Update user
        member.user.first_name = request.POST.get('first_name')
        member.user.last_name = request.POST.get('last_name')
        member.user.email = request.POST.get('email')
        member.user.save()
        
        # Update member
        member.phone = request.POST.get('phone')
        member.expiry_date = request.POST.get('expiry_date')
        member.is_active = request.POST.get('is_active') == 'on'
        member.save()
        
        return redirect('member_list')
    
    return render(request, 'gym/member_form.html', {'member': member, 'form_type': 'update'})

def member_delete(request, pk):
    member = get_object_or_404(Member, pk=pk)
    
    if request.method == 'POST':
        member.user.delete()  # This will also delete member due to CASCADE
        return redirect('member_list')
    
    return render(request, 'gym/member_confirm_delete.html', {'member': member})

# Payment CRUD
def payment_create(request):
    members = Member.objects.all()
    
    if request.method == 'POST':
        member_id = request.POST.get('member')
        amount = request.POST.get('amount')
        
        member = Member.objects.get(pk=member_id)
        Payment.objects.create(member=member, amount=amount)
        
        # Optionally extend membership when payment is made
        from datetime import date, timedelta
        member.expiry_date = date.today() + timedelta(days=30)  # Extend by 30 days
        member.is_active = True
        member.save()
        
        return redirect('payment_list')
    
    return render(request, 'gym/payment_form.html', {'members': members, 'form_type': 'create'})

def payment_delete(request, pk):
    payment = get_object_or_404(Payment, pk=pk)
    
    if request.method == 'POST':
        payment.delete()
        return redirect('payment_list')
    
    return render(request, 'gym/payment_confirm_delete.html', {'payment': payment})

# Attendance CRUD
def attendance_create(request):
    members = Member.objects.filter(is_active=True)
    
    if request.method == 'POST':
        member_id = request.POST.get('member')
        member = Member.objects.get(pk=member_id)
        Attendance.objects.create(member=member)
        return redirect('attendance_list')
    
    return render(request, 'gym/attendance_form.html', {'members': members})

def attendance_checkout(request, pk):
    attendance = get_object_or_404(Attendance, pk=pk)
    
    if request.method == 'POST' and not attendance.check_out:
        from django.utils import timezone
        attendance.check_out = timezone.now()
        attendance.save()
        return redirect('attendance_list')
    
    return redirect('attendance_list')

def attendance_delete(request, pk):
    attendance = get_object_or_404(Attendance, pk=pk)
    
    if request.method == 'POST':
        attendance.delete()
        return redirect('attendance_list')
    
    return render(request, 'gym/attendance_confirm_delete.html', {'attendance': attendance})

def add_trainer(request):
    if (request.method=="POST"):
        name=request.POST.get('trainer_name')
        phone=request.POST.get('trainer_phone')

        Member.objects.create(

            name=name,
            phone=phone,
        )
        return redirect('home') 
        
    return render(request,"add_trainer.html")


