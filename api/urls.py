from django.urls import path
from api.views import ConvertCurrencyView, ExchangeHistoryView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('convert/', ConvertCurrencyView.as_view(), name='convert_currency'),
    path('history/', ExchangeHistoryView.as_view(), name='exchange_history'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]