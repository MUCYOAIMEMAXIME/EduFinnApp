from django.urls import path
from core.views import TestingAPIView, TransactionListView, TransactionDetailView, transaction_form

urlpatterns = [
    # Home page (template to enter JSON)
    path('', transaction_form, name='transaction_form'),

    # Testing API (DRF browsable API)
    path('testing/', TestingAPIView.as_view(), name='testing'),

    # Transaction APIs
    path('transactions/', TransactionListView.as_view(), name='transaction-list'),
    path('transactions/<int:id>/', TransactionDetailView.as_view(), name='transaction-detail'),
]