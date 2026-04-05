from rest_framework.views import APIView
from rest_framework.response import Response

from services.zerodha_auth_service import ZerodhaAuthService


class ZerodhaStatusView(APIView):
    def get(self, request):
        service = ZerodhaAuthService()
        return Response({
            "authenticated": service.is_authenticated()
        })


class ZerodhaLoginUrlView(APIView):
    def get(self, request):
        service = ZerodhaAuthService()
        url = service.get_login_url()
        return Response({"login_url": url})


class ZerodhaTokenView(APIView):
    def post(self, request):
        request_token = request.data.get("request_token")

        service = ZerodhaAuthService()
        data = service.generate_access_token(request_token)

        return Response(data)
