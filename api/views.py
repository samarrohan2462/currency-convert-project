import requests
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from api.models import ExchangeHistory


class ConvertCurrencyView(APIView):
    """
    Convert currency using FreeCurrencyAPI
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):

        base = request.data.get("base")
        target = request.data.get("target")
        amount = request.data.get("amount")

        if not base or not target or not amount:
            return Response({"error": "base, target and amount are required"}, status=400)

        url = "https://api.freecurrencyapi.com/v1/latest"

        params = {
            "apikey": settings.FREECURRENCYAPI_KEY,
            "base_currency": base,
            "currencies": target
        }

        response = requests.get(url, params=params)

        if response.status_code != 200:
            return Response({"error": "Failed to fetch exchange rate"}, status=500)

        data = response.json()

        rate = data["data"].get(target)

        if not rate:
            return Response({"error": "Invalid currency"}, status=400)

        converted_amount = float(amount) * float(rate)


        # Save to database
        ExchangeHistory.objects.create(
            user=request.user,
            from_currency=base,
            to_currency=target,
            original_amount=amount,
            converted_amount=converted_amount,
            exchange_rate=float(rate)
        )

        return Response({
            "base_currency": base,
            "target_currency": target,
            "amount": amount,
            "exchange_rate": rate,
            "converted_amount": converted_amount
        })

# api/views.py
class ExchangeHistoryView(APIView):
    """
    Return conversion history for logged-in user
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        history = ExchangeHistory.objects.filter(user=request.user).order_by('-created_at')
        result = []

        for record in history:
            result.append({
                "from_currency": record.from_currency,
                "to_currency": record.to_currency,
                "original_amount": float(record.original_amount),
                "converted_amount": float(record.converted_amount),
                "exchange_rate": float(record.exchange_rate),
                "created_at": record.created_at
            })

        return Response(result)