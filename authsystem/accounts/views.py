from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import get_user_model, authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import GroupFeature, Document
from .forms import DocumentUploadForm, CustomUserCreationForm, SignInForm


def signup_view(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Account created successfully! Please login.")
            return redirect("signin")
        else:
            messages.error(request, "Invalid form submission.")
    else:
        form = CustomUserCreationForm()
    return render(request, "signup.html", {'form': form})


def signin_view(request):
    if request.method == "POST":
        form = SignInForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {username}!")
                return redirect("dashboard")
            else:
                messages.error(request, "Invalid username or password!")
    else:
        form = SignInForm()
    return render(request, "signin.html", {'form': form})


def logout_view(request):
    logout(request)
    return redirect("signin")

@login_required(login_url='signin')
def documents_view(request):
    try:
        features = GroupFeature.objects.get(group=request.user.group)
        if not features.has_documents:
            messages.error(request, "You don't have access to documents section.")
            return redirect('dashboard')

        documents = Document.objects.filter(user=request.user).order_by('-uploaded_at')
        form = DocumentUploadForm()

        return render(request, "documents.html", {
            'features': features,
            'documents': documents,
            'form': form,
            'active_page': 'documents',
            'allowed_extensions': '.pdf, .doc, .docx',
            'max_size': '5MB'
        })
    except GroupFeature.DoesNotExist:
        messages.error(request, "Group features not configured.")
        return redirect('dashboard')

@login_required(login_url='signin')
def verify_document(request, document_id):
    try:
        document = Document.objects.get(id=document_id)
        document.status = 'verified'
        document.save()
        messages.success(request, "Document verified successfully!")
    except Document.DoesNotExist:
        messages.error(request, "Document not found!")
    return redirect('documents')


from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.utils import timezone
from datetime import timedelta
import random

def generate_otp():
    return ''.join([str(random.randint(0, 9)) for _ in range(6)])

def forgot_password(request):
    if request.method == "POST":
        email = request.POST.get("email")
        User = get_user_model()
        
        try:
            user = User.objects.get(email=email)
            otp = generate_otp()
            user.otp = otp
            user.otp_created_at = timezone.now()
            user.save()
            
            # Send OTP via email
            send_mail(
                'Password Reset OTP',
                f'Your OTP for password reset is: {otp}\nValid for 10 minutes.',
                'noreply@yourdomain.com',
                [email],
                fail_silently=False,
            )
            
            request.session['reset_email'] = email
            messages.success(request, "OTP has been sent to your email!")
            return redirect('verify_otp')
            
        except User.DoesNotExist:
            messages.error(request, "No account found with this email!")
            
    return render(request, "forgot_password.html")

def verify_otp(request):
    if 'reset_email' not in request.session:
        return redirect('forgot_password')
        
    if request.method == "POST":
        otp = request.POST.get("otp")
        User = get_user_model()
        
        try:
            user = User.objects.get(email=request.session['reset_email'])
            if user.otp == otp and user.otp_created_at + timedelta(minutes=10) > timezone.now():
                request.session['otp_verified'] = True
                return redirect('reset_password')
            else:
                messages.error(request, "Invalid or expired OTP!")
        except User.DoesNotExist:
            messages.error(request, "Something went wrong!")
            
    return render(request, "verify_otp.html")

def reset_password(request):
    if 'reset_email' not in request.session or 'otp_verified' not in request.session:
        return redirect('forgot_password')
        
    if request.method == "POST":
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")
        
        if new_password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect('reset_password')
            
        User = get_user_model()
        try:
            user = User.objects.get(email=request.session['reset_email'])
            user.set_password(new_password)
            user.otp = None
            user.otp_created_at = None
            user.save()
            
            # Clear session
            del request.session['reset_email']
            del request.session['otp_verified']
            
            messages.success(request, "Password has been reset successfully!")
            return redirect('signin')
            
        except User.DoesNotExist:
            messages.error(request, "Something went wrong!")
            
    return render(request, "reset_password.html")

from django.db import connection

@login_required(login_url='signin')
def dashboard(request):
    documents = Document.objects.filter(user=request.user).order_by('-uploaded_at')
    try:
        features = GroupFeature.objects.get(group=request.user.group)
    except GroupFeature.DoesNotExist:
        features = GroupFeature.objects.create(
            group=request.user.group,
            has_records=True if request.user.group in ['SIG-1', 'SIG-2'] else False,
            has_agenda=True if request.user.group in ['SIG-1', 'SIG-2'] else False,
            has_documents=True if request.user.group in ['SIG-1', 'SIG-3'] else False
        )
    
    return render(request, "dashboard.html", {
        'features': features,
        'active_page': 'dashboard',
        'documents': documents
    })


@login_required(login_url='signin')
def records_view(request):
    features = GroupFeature.objects.get(group=request.user.group)
    if not features.has_records:
        return redirect('dashboard')
    return render(request, "records.html", {'features': features, 'active_page': 'records'})

@login_required(login_url='signin')
def agenda_view(request):
    features = GroupFeature.objects.get(group=request.user.group)
    if not features.has_agenda:
        return redirect('dashboard')
    return render(request, "agenda.html", {'features': features, 'active_page': 'agenda'})

@login_required(login_url='signin')
def documents_view(request):
    try:
        features = GroupFeature.objects.get(group=request.user.group)
        if not features.has_documents:
            messages.error(request, "You don't have access to documents section.")
            return redirect('dashboard')

        documents = Document.objects.filter(user=request.user).order_by('-uploaded_at')
        form = DocumentUploadForm()

        return render(request, "documents.html", {
            'features': features,
            'documents': documents,
            'form': form,
            'active_page': 'documents',
            'allowed_extensions': '.pdf, .doc, .docx',
            'max_size': '5MB'
        })
    except GroupFeature.DoesNotExist:
        messages.error(request, "Group features not configured.")
        return redirect('dashboard')

@login_required(login_url='signin')
def upload_document(request):
    if request.method == "POST":
        form = DocumentUploadForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                document = form.save(commit=False)
                document.user = request.user
                document.status = "pending"
                document.save()

                # Update user flags
                request.user.has_uploaded_document = True
                request.user.document_verified = False
                request.user.save(update_fields=['has_uploaded_document', 'document_verified'])

                messages.success(request, "Document uploaded successfully!")
                return redirect('documents')
            except Exception as e:
                messages.error(request, f"Error uploading document: {str(e)}")
        else:
            messages.error(request, "Invalid form submission. Please check file type and size.")
    return redirect('documents')
