from rest_framework import viewsets, permissions
from .models import Address, Event
from .serializer import AddressSerializer, EventSerializer
from rest_framework.permissions import IsAuthenticated
from django.http import HttpResponse
from django.utils.html import escape



class AddressViewSet(viewsets.ModelViewSet):
    queryset = Address.objects.all()
    serializer_class = AddressSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticated]

    def get_serializer_context(self):
        return {"request": self.request}

def mobile_redirect(request, uid, token):
    deep_link = f"myapp://reset/{uid}/{token}"

    # HTML auto-redirect that bypasses Django’s unsafe redirect check
    html = f"""
    <html>
      <head>
        <meta http-equiv="refresh" content="0; url={escape(deep_link)}" />
      </head>
      <body>
        <p>Opening app… If nothing happens, click below:</p>
        <a href="{escape(deep_link)}">Open App</a>
      </body>
    </html>
    """

    return HttpResponse(html)