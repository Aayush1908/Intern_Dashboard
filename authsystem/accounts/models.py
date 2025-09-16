from django.contrib.auth.models import AbstractUser
from django.db import models

SIG_CHOICES = [
    ("SIG-1", "SIG-1"),
    ("SIG-2", "SIG-2"),
    ("SIG-3", "SIG-3"),
]

class CustomUser(AbstractUser):
    group = models.CharField(max_length=10, choices=SIG_CHOICES, default="SIG-1")
    is_verified = models.BooleanField(default=False)
    verification_token = models.CharField(max_length=128, blank=True, null=True)
    otp = models.CharField(max_length=6, null=True, blank=True)
    otp_created_at = models.DateTimeField(null=True, blank=True)

    # NEW FIELDS for documents
    has_uploaded_document = models.BooleanField(default=False)
    document_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.username

class GroupFeature(models.Model):
    group = models.CharField(max_length=10, choices=SIG_CHOICES, unique=True)
    has_records = models.BooleanField(default=False)
    has_agenda = models.BooleanField(default=False)
    has_documents = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.group} Features"
    
    class Meta:
        db_table = 'sig_permissions'  # Custom table name in MySQL

class Document(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending Verification"),
        ("in_progress", "Verification in Progress"),
        ("verified", "Verified"),
    ]

    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    file = models.FileField(upload_to="documents/")
    uploaded_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")

    class Meta:
        db_table = "accounts_document"   # Explicitly set the table name

    def __str__(self):
        return f"{self.file.name} - {self.status}"
