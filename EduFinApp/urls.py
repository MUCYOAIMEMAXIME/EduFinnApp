from django.urls import path
from core.views import transaction_form, TransactionListView, TransactionDetailView

urlpatterns = [
    # Template view to enter JSON in the browser
    path('', transaction_form, name='transaction_form'),

    # API endpoints
    path('transactions/', TransactionListView.as_view(), name='transaction_list'),
    path('transactions/<int:id>/', TransactionDetailView.as_view(), name='transaction_detail'),
]