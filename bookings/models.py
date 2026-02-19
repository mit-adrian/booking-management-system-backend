from django.db import models


class Customer(models.Model):
    phone = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # ✅ Auto format names before saving
        if self.first_name:
            self.first_name = self.first_name.strip().title()

        if self.last_name:
            self.last_name = self.last_name.strip().title()

        if self.email:
            self.email = self.email.strip().lower()

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.phone})"


class Booking(models.Model):
    BOOKING_TYPE_CHOICES = [
        ("oneway", "One Way"),
        ("hourly", "Hourly"),
    ]

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("confirmed", "Confirmed"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    ]

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="bookings",
        null=True,
        blank=True,
    )

    type = models.CharField(max_length=20, choices=BOOKING_TYPE_CHOICES)

    pickup_address = models.CharField(max_length=255)
    dropoff_address = models.CharField(max_length=255, blank=True)

    pickup_date = models.DateField()
    pickup_time = models.TimeField()

    passengers = models.PositiveIntegerField(default=1)

    distance_text = models.CharField(max_length=50, blank=True)
    duration_text = models.CharField(max_length=50, blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        customer_name = (
            f"{self.customer.first_name} {self.customer.last_name}"
            if self.customer else "Unknown Customer"
        )
        return f"{customer_name} - {self.pickup_date}"

