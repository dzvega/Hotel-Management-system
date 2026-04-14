from django.shortcuts import render
from .models import Room, Booking
from django.db.models import Sum

def main_app(request):
    """
    Single-page entry point. 
    In a full Django setup, this would serve the index.html template.
    """
    rooms = Room.objects.all()
    bookings = Booking.objects.all()
    revenue = bookings.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    
    context = {
        'rooms': rooms,
        'bookings': bookings,
        'revenue': revenue,
    }
    return render(request, 'index.html', context)
