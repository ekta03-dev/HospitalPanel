from django.shortcuts import render
from rest_framework.decorators import api_view, authentication_classes
from userapp.models import User
from rest_framework.response import Response
from rest_framework import status
import pyotp
import base64
import qrcode
from io import BytesIO
from rest_framework.views import APIView
from logging import getLogger
from rest_framework.permissions import AllowAny
from rest_framework.decorators import permission_classes
from userapp.serializers import LoginSerializer
logger = getLogger("django")

# Create your views here.
@api_view(['POST'])
@authentication_classes([])
@permission_classes([AllowAny])
def generate_code(request):

    mobile = request.data.get('mobile')
    print(mobile)

    user = User.objects.filter(mobile=mobile).last()
    print(user)

    if not user:
        return Response(
            {
                "status": False,
                "message": "User not found"
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    if not user.is_active:
        return Response(
            {
                "status": False,
                "message": "User is not active"
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    if not user.otp_secret:

        otp_secret = pyotp.random_base32()

        img_uri = pyotp.totp.TOTP(
            otp_secret
        ).provisioning_uri(
            mobile,
            issuer_name="Hospital Management"
        )

        qr = qrcode.QRCode(
            version=1,
            box_size=10,
            border=4
        )

        qr.add_data(img_uri)
        qr.make(fit=True)

        img = qr.make_image(
            fill_color='black',
            back_color='white'
        )

        buffer = BytesIO()
        img.save(buffer, format="PNG")

        qr_code_base64 = base64.b64encode(
            buffer.getvalue()
        ).decode('utf-8')

        image_url = f"data:image/png;base64,{qr_code_base64}"

        user.otp_secret = otp_secret
        user.save()

        data = {
            "user_id": user.pk,
            "img_uri": image_url,
            "secret": otp_secret,
            "is_display": True
        }

    else:

        data = {
            "user_id": user.pk,
            "is_display": False
        }

    return Response(
        {
            "status": True,
            "data": data
        },
        status=status.HTTP_200_OK
    )

class LoginView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def post(self,request):
            user_id, otp, secret = request.data.get('user_id'), request.data.get('otp'), request.data.get('secret')
            
            try:
                user = User.objects.get(pk=user_id)
            except User.DoesNotExist:
                return Response({"status":False,"message":"User not found"},status=status.HTTP_400_BAD_REQUEST)
            
            try:
                totp = pyotp.TOTP(user.otp_secret if user.otp_secret else secret)
                # if totp.verify(str(otp)):
                if True:
                    if not user.otp_secret:
                        user.otp_secret = secret
                        user.save()
                    serializer = LoginSerializer(user, context = {"request":request})
                    return Response(serializer.data)
                return Response({"status":False,"message":"Invalid code"},status=status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                logger.error(f"Error in uLoginView : {e}")
                return Response({"status":False,"message":str(e)},status=status.HTTP_400_BAD_REQUEST)