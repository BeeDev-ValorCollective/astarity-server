# db_dumps

SQL files for seeding a local or test database.

## Rules

- **Synthetic data only.** These files are committed to git. Never put real user records or production dumps here.
- Reference data (e.g. categories and templates) and fake demo users are fine.
- Name files so the load order is obvious, e.g. `01_categories.sql`, `02_templates.sql`, `03_demo_users.sql`.

## Loading

```bash
mysql -u <user> -p <db_name> < 01_categories.sql
```

_Adjust if the database choice changes._

## Files

| File | Contents |
|------|----------|
| _None yet_ | |

---

[← Back to Repository README](../README.md)