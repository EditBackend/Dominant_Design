from django.urls import path
from django.contrib import admin
from .views import XizmatlarView, PortfolioView, VideoLoyihalarView,GalereyaView, HamkorlarimizView,TarifRejaListView, JamoaView,MurojaatCreateView


urlpatterns = [
    path('xizmatlar/', XizmatlarView.as_view(), name='xizmatlar'),
    path('portfolio/', PortfolioView.as_view(), name='portfolio'),
    path('videoloyihalar/', VideoLoyihalarView.as_view(), name='videoloyihalar'),
    path('galereya/', GalereyaView.as_view(), name='galereya'),
    path('hamkorlarimiz/', HamkorlarimizView.as_view(), name='hamkorlarimiz'),
    path('tariflar/', TarifRejaListView.as_view(), name='tariflar-list'),
    path('jamoa/', JamoaView.as_view(), name='jamoa'),
    path('murojaat/', MurojaatCreateView.as_view(), name='murojaat-create'),
]