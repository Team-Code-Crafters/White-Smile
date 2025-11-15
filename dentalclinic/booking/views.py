from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import AppointmentForm
from .models import Appointment
from django.views.decorators.cache import never_cache
from django.db.models import DateTimeField, Value, CharField
from django.db.models.functions import Cast, Concat



# ----------------- Frontend Pages -----------------
def index(request):
    return render(request, 'frontend/Index.html')

def about(request):
    return render(request, 'frontend/Aboutus.html')

def braces(request):
    return render(request, 'frontend/Braces.html')

def tips(request):
    return render(request, 'frontend/Tips.html')

def nutrition(request):
    return render(request, 'frontend/Nutrition.html')

def whiteteeth(request):
    return render(request, 'frontend/Whiteteeth.html')

def cosmetic(request):
    return render(request, 'frontend/Cosmetic.html')

def dental_implants(request):
    return render(request, 'frontend/Dental.html')

def rootcanal(request):
    return render(request, 'frontend/Rootcanal.html')

# ----------------- Appointment Booking -----------------
def book_appointment(request):
    """Handles the appointment booking form."""
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Your appointment has been booked successfully!")
            return render(request, 'booking/booking_success.html', {'form': form})
        else:
            messages.error(request, "⚠️ Please correct the errors below.")
    else:
        form = AppointmentForm()

    return render(request, 'booking/booking.html', {'form': form})


# ----------------- Admin Panel -----------------
def admin_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('admin_dashboard')
        else:
            messages.error(request, "Invalid credentials.")
    return render(request, 'booking/admin_login.html')

def admin_logout(request):
    logout(request)
    return redirect('admin_login')

@never_cache
@login_required
def admin_dashboard(request):
    # Combine date and time fields to sort properly (latest first)
    bookings = (
        Appointment.objects
        .annotate(
            datetime_str=Concat('date', Value(' '), 'time', output_field=CharField()),
            datetime_field=Cast('datetime_str', output_field=DateTimeField())
        )
        .order_by('-datetime_field')
    )

    # Group by date
    grouped_bookings = {}
    for booking in bookings:
        grouped_bookings.setdefault(booking.date, []).append(booking)

    return render(request, 'booking/admin_dashboard.html', {'grouped_bookings': grouped_bookings})

@login_required
def update_status(request, booking_id, status):
    booking = Appointment.objects.get(id=booking_id)
    booking.status = status
    booking.save()
    return redirect('admin_dashboard')
