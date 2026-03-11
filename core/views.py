from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny

from core.models import Testing, Transaction
from core.serializers import TestingSerializer, TransactionSerializer


# ----------------------------
# Function-based view for /testing/
# ----------------------------
def testing_view(request):
    """
    GET /testing/ -> Return all Testing records as JSON
    """
    queryset = Testing.objects.all()                    # Query all Testing objects
    serializer = TestingSerializer(queryset, many=True) # Serialize multiple objects
    return JsonResponse(serializer.data, safe=False)    # safe=False allows list output


# ----------------------------
# Optional: DRF-style Testing API view
# ----------------------------
class TestingAPIView(APIView):
    """
    GET /testing-api/ -> List all Testing objects (DRF)
    """
    permission_classes = [AllowAny]

    def get(self, request):
        queryset = Testing.objects.all()
        serializer = TestingSerializer(queryset, many=True)
        return Response(serializer.data)


# ----------------------------
# Template view for JSON input
# ----------------------------
def transaction_form(request):
    """
    Render a template where users can input JSON to POST to /transactions/
    URL: /
    """
    return render(request, 'core/testing.html')  # Ensure this template exists


# ----------------------------
# Transaction List/Create API
# ----------------------------
class TransactionListView(APIView):
    """
    GET  /transactions/  -> List all transactions
    POST /transactions/  -> Create a new transaction
    """
    permission_classes = [AllowAny]

    def get(self, request):
        transactions = Transaction.objects.all()
        serializer = TransactionSerializer(transactions, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = TransactionSerializer(data=request.data)
        if serializer.is_valid():
            if request.user.is_authenticated:
                serializer.save(user=request.user)
            else:
                serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ----------------------------
# Transaction Detail/Update/Delete API
# ----------------------------
class TransactionDetailView(APIView):
    """
    GET    /transactions/<id>/  -> Retrieve a single transaction
    PUT    /transactions/<id>/  -> Update a transaction
    DELETE /transactions/<id>/  -> Delete a transaction
    """
    permission_classes = [AllowAny]

    def get_object(self, id):
        try:
            return Transaction.objects.get(id=id)
        except Transaction.DoesNotExist:
            return None

    def get(self, request, id):
        transaction = self.get_object(id)
        if not transaction:
            return Response({"error": "Transaction not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = TransactionSerializer(transaction)
        return Response(serializer.data)

    def put(self, request, id):
        transaction = self.get_object(id)
        if not transaction:
            return Response({"error": "Transaction not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = TransactionSerializer(transaction, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id):
        transaction = self.get_object(id)
        if not transaction:
            return Response({"error": "Transaction not found"}, status=status.HTTP_404_NOT_FOUND)
        transaction.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)