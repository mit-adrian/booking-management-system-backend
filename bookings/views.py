from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction

from .models import Booking, Customer
from .serializers import BookingSerializer


class BookingViewSet(ModelViewSet):
    queryset = Booking.objects.select_related("customer").all()
    serializer_class = BookingSerializer

    def perform_create(self, serializer):
        data = self.request.data

        customer, _ = Customer.objects.get_or_create(
            phone=data["phone"],
            defaults={
                "first_name": data["first_name"],
                "last_name": data["last_name"],
                "email": data["email"],
            },
        )

        serializer.save(customer=customer)

    @action(detail=False, methods=["get"])
    def lookup_customer(self, request):
        phone = request.query_params.get("phone")

        if not phone:
            return Response(
                {"error": "Phone query parameter is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            customer = Customer.objects.get(phone=phone)
            return Response({
                "exists": True,
                "first_name": customer.first_name,
                "last_name": customer.last_name,
                "email": customer.email,
            })
        except Customer.DoesNotExist:
            return Response({"exists": False})
