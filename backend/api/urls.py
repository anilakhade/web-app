from django.urls import path
from .views import ZerodhaLoginUrlView, ZerodhaTokenView, ZerodhaStatusView

urlpatterns = [
    path("zerodha/status/", ZerodhaStatusView.as_view()),
    path("zerodha/login-url/", ZerodhaLoginUrlView.as_view()),
    path("zerodha/token/", ZerodhaTokenView.as_view()),
]
