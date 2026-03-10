from api.models import ExchangeHistory, CustomUser

class ExchangeRepository:
    """
    Handles all database operations for ExchangeHistory.
    """

    @staticmethod
    def create_exchange(user: CustomUser, from_currency: str, to_currency: str,
                        original_amount: float, converted_amount: float, rate: float) -> ExchangeHistory:
        """
        Create a new exchange record for the user.
        """
        exchange = ExchangeHistory.objects.create(
            user=user,
            from_currency=from_currency,
            to_currency=to_currency,
            original_amount=original_amount,
            converted_amount=converted_amount,
            exchange_rate=rate
        )
        return exchange

    @staticmethod
    def get_user_history(user: CustomUser):
        """
        Get all exchange records for a user, ordered by newest first.
        """
        return ExchangeHistory.objects.filter(user=user).order_by('-created_at')