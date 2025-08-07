from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response

# Create your views here.
class studentInfoview(APIView):
    def get(self, request):
     print("in GET method")
     return Response(request.data) 

class studentInfoview1(APIView):
    def get(self, request):
     print("in GET method")
     return Response(request.data)  

class studentInfoview2(APIView):    
    def post(self, request):
     print("in POST method")
     return Response(request.data)