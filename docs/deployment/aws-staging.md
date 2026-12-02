# ORMP AWS staging deployment

This repository contains a FastAPI backend and a React/Vite frontend. The
instructions below describe the static deployment contract; they do not run
the application or migrations.

## Backend image

Build from the `backend/` directory with `backend/Dockerfile`. The image uses
the dependency list in `backend/requirements.txt`, runs as `appuser`, and
starts:

```text
uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}
```

The platform must provide `PORT` when it assigns a non-default port. The
liveness check is `GET /api/health`; database readiness can be checked with
`GET /api/health/database` after the runtime database is configured.

The image does not copy `.env` files, virtual environments, Git metadata,
tests, or generated uploads. Database migrations are a separate, deliberate
deployment step and are not run by application startup or the image command.

## Frontend build

The production build is:

```text
npm run build
```

`vite build` writes the static site to `dist/`. Build-time variable
`VITE_API_BASE_URL` must contain the backend origin without a trailing slash.
`src/services/axios.ts` appends `/api`; the local fallback is only for local
development. Vite variables are embedded at build time, so changing the
backend URL requires a new frontend build.

The frontend can be hosted as static assets behind an AWS CDN/object store or
another static host. Configure SPA fallback to `index.html` for client-side
routes. The backend CORS allowlist must include the final frontend origin.

## Runtime application variables

Provide these through the deployment platform configuration or secret store;
do not commit their values:

- `DATABASE_URL`: runtime SQLAlchemy PostgreSQL URL.
- `CORS_ORIGINS`: comma-separated approved frontend origins.
- `JWT_SECRET_KEY`: required signing secret; there is no source-code fallback.
- `ACCESS_TOKEN_EXPIRE_MINUTES`: token lifetime.
- `SHAREPOINT_TENANT_ID`, `SHAREPOINT_CLIENT_ID`,
  `SHAREPOINT_CLIENT_SECRET`, `SHAREPOINT_SITE_ID`, `SHAREPOINT_DRIVE_ID`,
  `SHAREPOINT_FOLDER_ID`, `SHAREPOINT_SHARE_LINK`: optional Graph/SharePoint
  integration settings used by related features.

Frontend build variables are separate: `VITE_API_BASE_URL` and, if needed,
`VITE_ENABLE_LOGGING`.

## Fresh-RDS migration variables

The Fresh-RDS Alembic runner separately requires:

- `ORMP_FRESH_RDS_DATABASE_URL`
- `ORMP_FRESH_RDS_EXPECTED_DATABASE`
- `ORMP_FRESH_RDS_EXPECTED_ENVIRONMENT`
- `ORMP_FRESH_RDS_EXPECTED_ENDPOINT_IDENTITY`
- `ORMP_FRESH_RDS_EXPECTED_SERVER_IDENTITY`
- `ORMP_FRESH_RDS_EXPECTED_SYSTEM_IDENTIFIER`
- `ORMP_FRESH_RDS_APPROVED_DEPLOYMENT_IDENTITY`

These values belong only to an explicitly authorized migration job. They are
not substitutes for `DATABASE_URL`, and the migration environment must retain
its existing identity and empty-target safeguards.

## Known staging limitations

- `general_delete_requests` remains a deferred legacy contract; user deletion
  is explicitly unavailable when that table is absent.
- Engineer credential export remains restricted by
  `verify_local_staging_database()` to local `ormp_staging` and is not enabled
  for RDS.
- The username functional unique index is deferred from F0–F5 pending its
  separately approved preflight and migration.
- No AWS resources are provisioned by this repository change.

## AWS resources eventually required

A low-risk staging deployment will need, at minimum, a private PostgreSQL RDS
database, a backend compute/service target, a secret/configuration store, and
a static frontend host/CDN. Network controls must permit only the backend to
reach RDS, and the frontend origin must be explicitly allowed by backend CORS.
