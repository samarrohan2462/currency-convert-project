import requests
from api.repositories.exchange_repository import ExchangeRepository
from api.models import CustomUser
from decimal import Decimal
from django.conf import settings

# We'll store the FCA API key in environment variables (later)
FCA_API_KEY = settings.FREECURRENCYAPI_KEY
FCA_BASE_URL = "https://api.freecurrencyapi.com/v1/latest"

class ExchangeService:
    """
    Handles business logic for currency conversion.
    """

    @staticmethod
    def fetch_exchange_rate(from_currency: str, to_currency: str) -> Decimal:
        """
        Call the FCA API and get the exchange rate from `from_currency` to `to_currency`.
        """
        params = {
            "apikey": FCA_API_KEY,
            "base_currency": from_currency,
         "currencies": to_currency  
        }
        response = requests.get(FCA_BASE_URL, params=params)
        data = response.json()

        if "data" not in data or to_currency not in data["data"]:
            raise ValueError(f"Invalid currency or API response: {data}")

        rate = Decimal(str(data["data"][to_currency]))
        return rate

    @staticmethod
    def convert_currency(user: CustomUser, from_currency: str, to_currency: str, amount: float):
        """
        Perform currency conversion and save it in the database via repository.
        """
        rate = ExchangeService.fetch_exchange_rate(from_currency, to_currency)
        converted_amount = Decimal(amount) * rate

        # Save to DB
        exchange_record = ExchangeRepository.create_exchange(
            user=user,
            from_currency=from_currency,
            to_currency=to_currency,
            original_amount=amount,
            converted_amount=converted_amount,
            rate=rate
        )

        return {
            "from_currency": from_currency,
            "to_currency": to_currency,
            "original_amount": float(amount),
            "converted_amount": float(converted_amount),
            "rate": float(rate),
            "created_at": exchange_record.created_at
        }