# Astarity — userApp

Handles accounts and login: email and password, Sign in with Apple and Google sign-in. See `docs/decisions.md` (D5) for the login design.

---

## Layout

```text
userApp/
  models.py         User, LinkedAccount
  admin.py          Django admin for users (linked accounts shown inline, read only)
  views/
    auth_views.py   register, login, logout, refresh, password reset, Apple / Google sign-in
    user_views.py   signed-in user: profile, change password or email, delete account
  urls/
    auth_urls.py    mounted at api/auth/
    user_urls.py    mounted at api/user/
  tests/
    test_models.py
```

Each views file has a matching urls file. Add new areas the same way (for example `views/admin_views.py` + `urls/admin_urls.py`) and mount them in `server/urls.py`.

## Models

**User:** email is the login field and there is no username. Emails are stored in lowercase. Users who only sign in with Apple or Google have an unusable password.

**LinkedAccount:** an Apple or Google login attached to a user. Matched on `provider` + `provider_user_id` (the identity token's `sub`), never on email. One account per provider per user.

## Endpoints

None yet. Built in Phase 1. Request and response shapes go in `docs/api.md` first.

## Tests

```
python manage.py test userApp
```

Every endpoint gets a test showing user A can't access user B's data.
