from django.contrib import admin
from .models import Booking, Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "phone", "email", "created_at")


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "get_first_name",
        "get_last_name",
        "get_phone",
        "pickup_date",
        "type",
        "created_at",
    )

    def get_first_name(self, obj):
        return obj.customer.first_name
    get_first_name.short_description = "First Name"

    def get_last_name(self, obj):
        return obj.customer.last_name
    get_last_name.short_description = "Last Name"

    def get_phone(self, obj):
        return obj.customer.phone
    get_phone.short_description = "Phone"
