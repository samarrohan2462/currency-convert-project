from rest_framework import serializers
from api.models import ExchangeHistory, CustomUser

class ExchangeHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ExchangeHistory
        fields = [
            "id",
            "from_currency",
            "to_currency",
            "original_amount",
            "converted_amount",
            "exchange_rate",
            "created_at"
        ]

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ["id", "email"]