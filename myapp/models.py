from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.utils.translation import gettext_lazy as _

# -------------------------------
# 1️⃣ Custom User model
# -------------------------------

class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("The Email field must be set")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")

        return self.create_user(email, password, **extra_fields)

class User(AbstractUser):
    username = None  
    email = models.EmailField(_("email address"), unique=True)
    first_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100, blank=True)
    profile_image = models.ImageField(upload_to="profiles/", blank=True, null=True)
    fayda_front = models.ImageField(upload_to="fayda/", blank=True, null=True)
    fayda_back = models.ImageField(upload_to="fayda/", blank=True, null=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []  # no username required

    objects = CustomUserManager()  # ✅ Use the new manager

    def __str__(self):
        return self.email
# -------------------------------
# 2️⃣ Address model
# -------------------------------
class Address(models.Model):
    city = models.CharField(max_length=100)
    region = models.CharField(max_length=100)
    home_address = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.city}, {self.region}"


# -------------------------------
# 3️⃣ Event model with title choices
# -------------------------------
class Event(models.Model):
    EVENT_CHOICES = [
        ("party", "Party"),
        ("concert", "Concert"),
        ("conference", "Conference"),
        ("wedding", "Wedding"),
        ("meetup", "Meetup"),
        ("festival", "Festival"),
    ]

    event_image = models.ImageField(upload_to="events/", null=True, blank=True)
    title = models.CharField(max_length=50, choices=EVENT_CHOICES)
    description = models.TextField()
    location = models.ForeignKey(Address, on_delete=models.CASCADE, related_name="events")
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    guest_fullname = models.TextField()
    guest_email = models.EmailField()
    event_creator = models.ForeignKey("User", on_delete=models.CASCADE, related_name="events")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_title_display()} by {self.event_creator.email}"