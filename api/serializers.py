from rest_framework import serializers
from api.models import ExchangeHistory, CustomUser


class ConvertCurrencySerializer(serializers.Serializer):
    from_currency = serializers.CharField(max_length=10)
    to_currency = serializers.CharField(max_length=10)
    amount = serializers.FloatField()
    from rest_framework import serializers


class ConvertCurrencySerializer(serializers.Serializer):
    from_currency = serializers.CharField(max_length=3)
    to_currency = serializers.CharField(max_length=3)
    amount = serializers.FloatField()

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Amount must be greater than zero.")
        return value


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