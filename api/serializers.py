from rest_framework import serializers
from .models import Xizmatlar, Portfolio, VideoLoyihalar, Galereya, Hamkorlarimiz, TarifReja, Jamoa, Murojaat

class XizmatlarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Xizmatlar
        fields = '__all__'


class PortfolioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Portfolio
        fields = '__all__'


class VideoLoyihalarSerializer(serializers.ModelSerializer):
    class Meta:
        model = VideoLoyihalar
        fields = '__all__'


class GalereyaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Galereya
        fields = '__all__'


class HamkorlarimizSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hamkorlarimiz
        fields = '__all__'

class TarifRejaSerializer(serializers.ModelSerializer):
    features = serializers.SerializerMethodField()

    class Meta:
        model = TarifReja
        fields = ['id', 'name', 'price', 'description', 'features']

    def get_features(self, obj):
        return obj.feature_list()


class JamoaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Jamoa
        fields = '__all__'

class MurojaatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Murojaat
        fields = '__all__'