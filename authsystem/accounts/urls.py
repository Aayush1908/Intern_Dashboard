from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("captcha/", include('captcha.urls')),
    path("", include("accounts.urls")),
]

from django.urls import path
from . import views

urlpatterns = [
    path("", views.signin_view, name="home"),
    path("signup/", views.signup_view, name="signup"),
    path("signin/", views.signin_view, name="signin"),
    path("logout/", views.logout_view, name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("records/", views.records_view, name="records"),
    path("agenda/", views.agenda_view, name="agenda"),
    path("documents/", views.documents_view, name="documents"),
    path("verify-document/<int:document_id>/", views.verify_document, name="verify_document"),
    path("upload-document/", views.upload_document, name="upload_document"),
    path("forgot-password/", views.forgot_password, name="forgot_password"),
    path("verify-otp/", views.verify_otp, name="verify_otp"),
    path("reset-password/", views.reset_password, name="reset_password"),
]
