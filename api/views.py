from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from api.serializers import ConvertCurrencySerializer
from api.repositories.exchange_repository import ExchangeRepository
from api.utils.exchange_rate import get_exchange_rate



class ConvertCurrencyView(APIView):
    """
    Convert currency using FreeCurrencyAPI
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):

        # Validate request data using serializer
        serializer = ConvertCurrencySerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=400)

        data = serializer.validated_data

       from_currency = data["from_currency"]
        to_currency = data["to_currency"]
        amount = data["amount"]

        rate = get_exchange_rate(from_currency, to_currency)

        converted_amount = amount * rate

        ExchangeRepository.create_exchange(
            user=request.user,
            from_currency=from_currency,
            to_currency=to_currency,
            original_amount=amount,
            converted_amount=converted_amount,
            rate=rate
        )

        return Response({
            "from_currency": from_currency,
            "to_currency": to_currency,
            "original_amount": amount,
            "converted_amount": converted_amount,
            "exchange_rate": rate
        }, status=status.HTTP_200_OK)


class ExchangeHistoryView(APIView):
    """
    Return conversion history for logged-in user
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):

        history = ExchangeRepository.get_user_history(request.user)

        serializer = ExchangeHistorySerializer(history, many=True)

        return Response(serializer.data)