



from django.http import JsonResponse
from django.shortcuts import render
from core.models import Testing

def testing_view(request):
 
   return JsonResponse({'message': 'Hello, world!'})