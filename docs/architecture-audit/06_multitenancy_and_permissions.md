# Multitenancy and permissions

## Current model

`User.company_id` is nullable and points to one default company. `UserCompany` provides many-to-many company access with a unique `(user_id, company_id)` constraint. `auth_service.get_user_authorized_company_ids()` returns all active companies for Main Admin, otherwise `user_companies` plus the legacy/default `user.company_id`. `enforce_company_isolation()` validates requested company IDs and is used by engineer, schedule, skill, admin, client, and related paths.

Role aliases are explicit but inconsistent by historical name: Main Admin/Global Admin, Manager/Company Admin, Ops Executive/Resource Manager, Engineer/Field Engineer, and Client/CLIENT/Client. Frontend guards in `RouteGuards.tsx` repeat these aliases.

## Backend controls

Object-level helpers `get_engineer_and_verify()` and `get_schedule_and_verify()` load the object, derive company through the engineer, enforce company isolation, and enforce engineer self-service. List endpoints validate company query parameters before passing them into service queries. Services such as `engineer_service.get_engineers_paginated()` add `Engineer.company_id` filters.

## Risks

1. Cross-company safety depends on every list and mutation path calling the helper or applying the same filter. A missed path can leak data even if the frontend selector is correct. This is HIGH risk for a new site scope.
2. `company_id` is nullable on users, and the fallback behavior can return an empty or default scope; endpoint-specific handling must be reviewed.
3. `Main Admin` is global by design; site permissions must not accidentally turn “all companies” into “all sites” without an explicit policy.
4. Existing audit logs store company context but do not enforce it through ORM FKs.
5. Frontend `CompanyContext` persists active company IDs in local storage and request services often pass company IDs; this is a UX/context mechanism, not an authorization boundary.

## Vishay implication

VNL and VSIG must be site rows under the single Vishay company. Site authorization should be derived from the user’s authorized company plus an explicit site permission policy, or—if all Vishay company users may access both sites—be enforced only as company-scoped access with site filters for visibility. This business decision is still required. Never treat site code as a tenant ID.

Confidence: HIGH for current company authorization code; MEDIUM for complete endpoint coverage because authorization is distributed across many routers/services.
