# from django.shortcuts import render
# from django.shortcuts import render
# from django.http import HttpResponse
# from .forms import exampleform
# from django.http import HttpResponse
# from django.shortcuts import render
# from .serializers import CustomUserAcctSerializer
# from rest_framework.decorators import api_view,permission_classes
# from rest_framework.response import Response
# from rest_framework import status

# # Create your views here.

# # classbase view: This is what django has already written for you, it is not advisable to use as a beginner
# # function base view: This is written your view by yourself without writing the one django already use
# @api_view("POST")
# def register_user(request):
#     serializer = CustomUserAcctSerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response("User created successfully", status=status.HTTP_201_CREATED)
#     return Response(serializer.errors, status.HTTP_400_BAD_REQUEST)





# def contact_page(request):
#     if request.method == "POST":
#         form = exampleform(request.POST)
#         if form.is_valid():
#             #process the data in form.cleaned data
#             name = form.cleaned_data['name']
#             email = form.cleaned_data['email']
#             message = form.cleaned_data['message']
#             # Here you can save the data or send an email e.t.c

#             return HttpResponse(f"Hello World")
#     else:
#         form = exampleform()
#     return render(request, "form.html",{'form':form})


from django.shortcuts import render, redirect
from django.http import HttpResponse
from .forms import exampleform
from .serializers import CustomUserAcctSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from .models import CustomUserAcct
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated






@api_view(["GET", "POST"]) 
def list_create_user(request):
    if request.method == "GET":
        all_user=CustomUserAcctSerializer.objects.all()
        serializer=CustomUserAcctSerializer(all_user, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == "POST":
        serializer=CustomUserAcctSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response("user created successfully", status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status.HTTP_400_BAD_REQUEST)

@csrf_exempt
@api_view(["POST"])
def login_user(request):
    email=request.data.get("email")
    password=request.data.get("password")
    
    user=authenticate(email=email, password=password)
    if user:
        refresh = RefreshToken.for_user(user)
        return Response({
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        })
    return Response({'detail': 'Invalid credentials'}, status=status.HTTP_401_UNATHORIZED)


@api_view(['GET', "PUT", "PATCH", "DELETE"])
@permission_classes([IsAuthenticated])
def update_profile(request, pk):
    user=get_object_or_404(CustomUserAcct, pk=pk)
    
    
# THE SECURITY CHECK (Authorization] 
# "If you are NOT the owner AND you are NOT a superuser you cant edit a profile" 
    if request.user != user and not request.user.is_superuser:
        return Response(
            {'message': 'You do not have permission to edit this profile.'},
            status=status.HTP_403_FORBIDDEN
            )
        # what if i want admin to be able to change the users profile but not be able to chage there password, then i will include the update in my serializer
    
    if request.method == 'GET':
    # serializer = CustomserSerializer(Customuser, user) wrong
        serializer = CustomUserAcctSerializer(user) 
        return Response(serializer.data, status.HTTP_200_0K) 
    
    elif request.method == 'PUT':
        # serializer = CustomUserSerializer(user, ata=request.data) 
        serializer = CustomUserAcctSerializer(user, data=request.data, context={'request':request})
        if serializer.is_valid():
            serializer.save() 
            return Response("update successful", status. MTTP_200_0K) 
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
     
    elif request.method == 'PATCH':
        # serializer = CustomUserSerializer(user, data-request data, partial=True)
        serializer = CustomUserAcctSerializer(user, data=request.data, partlal=True, context={'request': request}) 
        if serializer.is_valid():
            serializer.save()
            return Response("update successful", status.HTTP_200_0K) 
    elif request.method == 'DELETE':
        user.delete()
        return Response("user deleted successfully", status.HTP_200_0K)





# Create your views here.
def contact_page(request):
    if request.method == "POST":
        form = exampleform(request.POST)
        if form. is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']
            return HttpResponse(f"Thank you {name}, we have received your message")
    else:
        form = exampleform()
    return render(request, "form.html", {'form': form})


def user_home_page(request):
    return HttpResponse("Hello World!!!")