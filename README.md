# astarity-server

Backend for **Astarity**, a personal health organization app by BeeDev Services LLC.
*Connect the dots. Find clarity.*

| Repo | Role |
|------|------|
| `astarity-app` | Expo / React Native mobile app |
| `astarity-client` | Public website |
| `astarity-server` | Backend services (this repo) |

## Folders

| Folder | What it is | README |
|--------|-----------|--------|
| [`server/`](server/README.md) | Django + DRF API: accounts, health records, templates, reports | [server/README.md](server/README.md) |
| [`mailServer/`](mailServer/README.md) | Express / Node mail server for the contact form | [mailServer/README.md](mailServer/README.md) |
| [`db_dumps/`](db_dumps/README.md) | SQL files for seeding (synthetic data only) | [db_dumps/README.md](db_dumps/README.md) |

**Status:** Phase 0, setup. Nothing has been built yet.

> This repo backs an app that stores personal health information. Never commit real user records, production database dumps, `.env` files or credentials.