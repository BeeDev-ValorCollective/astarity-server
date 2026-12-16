from django.db import IntegrityError
from django.test import TestCase

from userApp.models import LinkedAccount, User

# Synthetic test data only. Never use real people's details.


class UserManagerTests(TestCase):
    def test_create_user_with_email_and_password(self):
        user = User.objects.create_user(email='test.user@example.com', password='a-strong-test-pass-1')
        self.assertEqual(user.email, 'test.user@example.com')
        self.assertTrue(user.check_password('a-strong-test-pass-1'))
        self.assertTrue(user.has_usable_password())
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
        self.assertFalse(user.is_verified)

    def test_email_is_required(self):
        with self.assertRaises(ValueError):
            User.objects.create_user(email='', password='a-strong-test-pass-1')

    def test_email_is_stored_lowercase(self):
        user = User.objects.create_user(email='Mixed.Case@Example.COM', password='a-strong-test-pass-1')
        self.assertEqual(user.email, 'mixed.case@example.com')

    def test_same_email_different_case_is_rejected(self):
        User.objects.create_user(email='dupe@example.com', password='a-strong-test-pass-1')
        with self.assertRaises(IntegrityError):
            User.objects.create_user(email='DUPE@example.com', password='a-strong-test-pass-1')

    def test_user_without_password_cannot_log_in_with_one(self):
        # Apple or Google only accounts.
        user = User.objects.create_user(email='social.only@example.com')
        self.assertFalse(user.has_usable_password())

    def test_create_superuser(self):
        admin = User.objects.create_superuser(email='admin@example.com', password='a-strong-test-pass-1')
        self.assertTrue(admin.is_staff)
        self.assertTrue(admin.is_superuser)

    def test_superuser_requires_password(self):
        with self.assertRaises(ValueError):
            User.objects.create_superuser(email='admin@example.com', password=None)


class LinkedAccountTests(TestCase):
    def setUp(self):
        self.user_a = User.objects.create_user(email='user.a@example.com')
        self.user_b = User.objects.create_user(email='user.b@example.com')

    def test_same_provider_id_cannot_link_to_two_users(self):
        LinkedAccount.objects.create(
            user=self.user_a, provider=LinkedAccount.Provider.APPLE, provider_user_id='apple-sub-001'
        )
        with self.assertRaises(IntegrityError):
            LinkedAccount.objects.create(
                user=self.user_b, provider=LinkedAccount.Provider.APPLE, provider_user_id='apple-sub-001'
            )

    def test_user_can_link_one_account_per_provider(self):
        LinkedAccount.objects.create(
            user=self.user_a, provider=LinkedAccount.Provider.GOOGLE, provider_user_id='google-sub-001'
        )
        with self.assertRaises(IntegrityError):
            LinkedAccount.objects.create(
                user=self.user_a, provider=LinkedAccount.Provider.GOOGLE, provider_user_id='google-sub-002'
            )

    def test_user_can_link_both_apple_and_google(self):
        LinkedAccount.objects.create(
            user=self.user_a, provider=LinkedAccount.Provider.APPLE, provider_user_id='apple-sub-002'
        )
        LinkedAccount.objects.create(
            user=self.user_a, provider=LinkedAccount.Provider.GOOGLE, provider_user_id='google-sub-003'
        )
        self.assertEqual(self.user_a.linked_accounts.count(), 2)

    def test_deleting_user_deletes_linked_accounts(self):
        LinkedAccount.objects.create(
            user=self.user_a, provider=LinkedAccount.Provider.APPLE, provider_user_id='apple-sub-003'
        )
        self.user_a.delete()
        self.assertFalse(LinkedAccount.objects.filter(provider_user_id='apple-sub-003').exists())
