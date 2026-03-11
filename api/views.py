from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from api.serializers import ConvertCurrencySerializer, ExchangeHistorySerializer
from api.services.exchange_service import ExchangeService
from api.repositories.exchange_repository import ExchangeRepository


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

        # Call service layer
        result = ExchangeService.convert_currency(
            user=request.user,
            from_currency=data["from_currency"],
            to_currency=data["to_currency"],
            amount=data["amount"]
        )

        return Response(result)


class ExchangeHistoryView(APIView):
    """
    Return conversion history for logged-in user
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        history = ExchangeRepository.get_user_history(request.user)
        serializer = ExchangeHistorySerializer(history, many=True)
        return Response(serializer.data)