from django.contrib.auth import authenticate
from django.core.mail import send_mail
from django.conf import settings

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Student
from .serializers import StudentLoginSerializer



class StudentLoginAPIView(APIView):
    def post(self, request):
        serializer = StudentLoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        password = serializer.validated_data['password']

        user = authenticate(request, email=email, password=password)
        if not user:
            return Response(
                {"detail": "Invalid email or password"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        if not user.is_student:
            return Response(
                {"detail": "Not a student account"},
                status=status.HTTP_403_FORBIDDEN
            )
        
        subject = "Student Login Successful"
        message = f"""
Hello {user.full_name},

You have successfully logged in to the system.

Email: {user.email}
Login time: {user.date_joined}

If this was not you, please contact support immediately.
"""
        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            [user.email],
            fail_silently=False
        )

        return Response(
            {"detail": "Login successful. Email sent."},
            status=status.HTTP_200_OK
        )
