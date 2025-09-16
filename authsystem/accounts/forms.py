from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, Document, SIG_CHOICES
from captcha.fields import CaptchaField
import os

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    group = forms.ChoiceField(choices=SIG_CHOICES, required=True)
    captcha = CaptchaField()

    class Meta:
        model = CustomUser
        fields = ("username", "email", "password1", "password2", "group")

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if CustomUser.objects.filter(email=email).exists():
            raise forms.ValidationError("This email address is already in use.")
        return email

class SignInForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)
    captcha = CaptchaField()

class DocumentUploadForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ['file']
        widgets = {
            'file': forms.FileInput(attrs={
                'accept': '.pdf,.doc,.docx',
                'class': 'form-control',
                'required': True
            })
        }

    def clean_file(self):
        file = self.cleaned_data.get('file')
        if not file:
            raise forms.ValidationError("Please select a file to upload.")

        # Check file size
        if file.size > 5 * 1024 * 1024:  # 5MB
            raise forms.ValidationError("File size must not exceed 5MB.")

        # Check file extension
        allowed_extensions = ['.pdf', '.doc', '.docx']
        ext = os.path.splitext(file.name)[1].lower()
        if ext not in allowed_extensions:
            raise forms.ValidationError(
                f"Only {', '.join(allowed_extensions)} files are allowed."
            )

        return file

class ForgotPasswordForm(forms.Form):
    email = forms.EmailField(required=True)

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not CustomUser.objects.filter(email=email).exists():
            raise forms.ValidationError("No account found with this email address.")
        return email

class OTPVerificationForm(forms.Form):
    otp = forms.CharField(
        max_length=6,
        min_length=6,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter 6-digit OTP'
        })
    )

class ResetPasswordForm(forms.Form):
    new_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter new password'
        }),
        min_length=8
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm new password'
        })
    )

    def clean(self):
        cleaned_data = super().clean()
        new_password = cleaned_data.get('new_password')
        confirm_password = cleaned_data.get('confirm_password')

        if new_password and confirm_password:
            if new_password != confirm_password:
                raise forms.ValidationError("Passwords do not match.")
            
            # Password strength validation
            if len(new_password) < 8:
                raise forms.ValidationError("Password must be at least 8 characters long.")
            if not any(char.isdigit() for char in new_password):
                raise forms.ValidationError("Password must contain at least one number.")
            if not any(char.isupper() for char in new_password):
                raise forms.ValidationError("Password must contain at least one uppercase letter.")

        return cleaned_data
