from django.db import models

class Room(models.Model):
    ROOM_TYPES = [
        ('GS', 'Grand Suite'),
        ('DX', 'Deluxe Room'),
        ('ST', 'Standard Room'),
    ]
    room_number = models.IntegerField(unique=True)
    room_type = models.CharField(max_length=2, choices=ROOM_TYPES)
    price_per_night = models.DecimalField(max_digits=10, decimal_places=2) # In Rupees (₹)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"Room {self.room_number} - {self.get_room_type_display()}"

class Booking(models.Model):
    guest_name = models.CharField(max_length=100) # e.g., Rajesh Kumar
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    booking_date = models.DateField(auto_now_add=True)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.guest_name} - Room {self.room.room_number}"
