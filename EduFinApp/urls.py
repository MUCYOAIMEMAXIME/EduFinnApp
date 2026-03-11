from django.contrib import admin
from django.urls import path
from core.views import transaction_form, TransactionListView, TransactionDetailView, TestingAPIView

urlpatterns = [
    # Admin panel
    path('admin/', admin.site.urls),

    # Template page
    path('', transaction_form, name='transaction_form'),

    # Transaction APIs
    path('transactions/', TransactionListView.as_view(), name='transaction_list'),
    path('transactions/<int:id>/', TransactionDetailView.as_view(), name='transaction_detail'),

    # Testing API
    path('testing/', TestingAPIView.as_view(), name='testing'),
]