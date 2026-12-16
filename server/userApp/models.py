from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models


class UserManager(BaseUserManager):
    """Creates users with email as the login field instead of a username."""

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Email is required')
        email = self.normalize_email(email).lower()
        user = self.model(email=email, **extra_fields)
        if password:
            user.set_password(password)
        else:
            # Apple or Google only accounts never get a password they could log in with.
            user.set_unusable_password()
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        if not extra_fields.get('is_staff') or not extra_fields.get('is_superuser'):
            raise ValueError('Superuser must have is_staff=True and is_superuser=True')
        if not password:
            raise ValueError('Superuser must have a password')
        return self.create_user(email, password, **extra_fields)


class User(AbstractUser):
    username = None
    email = models.EmailField(unique=True)
    # True once the email address is confirmed. Apple and Google sign-ins count as
    # confirmed when the provider's token says the email is verified.
    is_verified = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = UserManager()

    def save(self, *args, **kwargs):
        # Store emails in lowercase so the same address can't be registered twice
        # with different capitalization.
        if self.email:
            self.email = self.email.strip().lower()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.email


class LinkedAccount(models.Model):
    """An Apple or Google login attached to a user.

    Logins are matched on provider + provider_user_id (the token's `sub` claim),
    never on email. Emails can change, and Apple may give a private relay address.
    """

    class Provider(models.TextChoices):
        APPLE = 'apple', 'Apple'
        GOOGLE = 'google', 'Google'

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='linked_accounts')
    provider = models.CharField(max_length=20, choices=Provider.choices)
    provider_user_id = models.CharField(max_length=255)
    # Email the provider gave when the account was linked. May be an Apple relay
    # address. Kept for reference only, not used for matching.
    provider_email = models.EmailField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)
    last_used_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['provider', 'provider_user_id'],
                name='unique_provider_account',
            ),
            models.UniqueConstraint(
                fields=['user', 'provider'],
                name='unique_provider_per_user',
            ),
        ]

    def __str__(self):
        return f'{self.user.email} ({self.get_provider_display()})'
