from rest_framework import generics
from .models import Murojaat
from .serializers import MurojaatSerializer, TarifRejaSerializer
from django.core.mail import send_mail
from django.conf import settings
from .models import Xizmatlar, Portfolio, VideoLoyihalar, Galereya, Hamkorlarimiz,Jamoa,TarifReja
from .serializers import XizmatlarSerializer, PortfolioSerializer, VideoLoyihalarSerializer,GalereyaSerializer, HamkorlarimizSerializer, JamoaSerializer,TarifRejaSerializer


class XizmatlarView(generics.ListAPIView):
    queryset = Xizmatlar.objects.all()
    serializer_class = XizmatlarSerializer


class PortfolioView(generics.ListAPIView):
    queryset = Portfolio.objects.all()
    serializer_class = PortfolioSerializer


class VideoLoyihalarView(generics.ListAPIView):
    queryset = VideoLoyihalar.objects.all()
    serializer_class = VideoLoyihalarSerializer


class GalereyaView(generics.ListAPIView):
    queryset = Galereya.objects.all()
    serializer_class = GalereyaSerializer


class HamkorlarimizView(generics.ListAPIView):
    queryset = Hamkorlarimiz.objects.all()
    serializer_class = HamkorlarimizSerializer


class TarifRejaListView(generics.ListAPIView):
    queryset = TarifReja.objects.all()
    serializer_class = TarifRejaSerializer



class JamoaView(generics.ListAPIView):
    queryset = Jamoa.objects.all()
    serializer_class = JamoaSerializer


class MurojaatCreateView(generics.CreateAPIView):
    queryset = Murojaat.objects.all()
    serializer_class = MurojaatSerializer

    def perform_create(self, serializer):
        murojaat = serializer.save()
        # Email yuborish
        send_mail(
            subject=f"Yangi murojaat: {murojaat.ism}",
            message=f"Ism: {murojaat.ism}\nTelefon: {murojaat.telefon}\nXabar: {murojaat.xabar}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.ADMIN_EMAIL],
            fail_silently=False,
        )