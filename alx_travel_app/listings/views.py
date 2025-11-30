from rest_framework import viewsets
from .models import Listing, Booking
from .serializers import ListingSerializer, BookingSerializer

class ListingViewSet(viewsets.ModelViewSet):
    """
    API endpoint for Listing CRUD operations.
    Provides:
    - GET    /api/listings/
    - POST   /api/listings/
    - GET    /api/listings/<id>/
    - PUT    /api/listings/<id>/
    - DELETE /api/listings/<id>/
    """
    queryset = Listing.objects.all()
    serializer_class = ListingSerializer


class BookingViewSet(viewsets.ModelViewSet):
    """
    API endpoint for Booking CRUD operations.
    Provides:
    - GET    /api/bookings/
    - POST   /api/bookings/
    - GET    /api/bookings/<id>/
    - PUT    /api/bookings/<id>/
    - DELETE /api/bookings/<id>/
    """
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

