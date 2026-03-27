# Frontend-Backend Integration TODO
Backend-only folder (C:/Users/Teja Dithya/Music/horizon-sync) - Frontend removed.

**Integration Complete**:
- Separate frontend at C:/Users/Teja Dithya/Music/horizon frontend integrated & verified.
- Auth, API services, pages ready for Identity/Core endpoints.
- Run `nx serve platform` there for full app.

This folder now backend-focused (core/identity services).

- [ ] libs/shared/store/src/user-store.ts: Add login/logout/fetchMe actions, JWT storage
- [ ] apps/platform/src/app/services/auth.ts: Queries/mutations for /api/v1/auth (login/register/refresh/me)
- [ ] apps/platform/src/app/AppRoutes.tsx: ProtectedRoute wrapper with auth check
- [ ] apps/platform/src/app/components/Login.tsx: Form → login mutation

## [ ] 3. Shared API Services
- [ ] libs/shared/ui/src/services/identity.ts: Users/orgs/roles/permissions
- [ ] libs/shared/ui/src/services/core.ts: Items/groups/prices/customers/suppliers/warehouses etc. (CRUD hooks)

## [ ] 4. Platform/Inventory Pages (Priority 2: Inventory first)
- [ ] apps/platform/src/app/pages/Dashboard.tsx: Summary queries (user/org/items count)
- [ ] apps/inventory/src/app/pages/Items.tsx: TanStack Table + Query (list/create/update/delete items)
- [ ] Similar for customers/suppliers/invoices (5-10 pages)

## [ ] 5. UI Enhancements
- [ ] libs/shared/ui/src/components/DataTable.tsx: Generic table with Query integration
- [ ] Forms/Modals for CRUD using React Hook Form + Zod

## [ ] 6. Testing & Polish
- [ ] nx test platform/inventory
- [ ] nx serve platform --devRemotes=inventory
- [ ] E2E: Update *-e2e specs

Progress: 0/6 complete

