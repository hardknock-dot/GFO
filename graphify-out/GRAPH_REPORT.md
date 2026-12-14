# Graph Report - GFO  (2026-12-14)

## Corpus Check
- 642 files · ~1,361,248 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 100 file(s) not represented in the graph (top: .css 86, (none) 5, .example 3)

## Summary
- 5169 nodes · 16257 edges · 244 communities (145 shown, 99 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 745 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `89446acd`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- EngineerProfilePage.tsx
- engineers.py
- ClientPortalPage.tsx
- UploadPage.tsx
- EngineerIonSkillMatrixTab.tsx
- list_ion_experiences
- request_engineer_deletion
- test_f0_4c_silent_noop.py
- index.ts
- client_service.py
- dashboard_service.py
- upload.py
- routers/visa.py
- CompanyContext.tsx
- company_theme_service.py
- IonSkillAssessment
- typing
- lib
- log_audit
- test_engineer_matching.py
- users.py
- SiteAccessPage.tsx
- useEngineerSelfService.ts
- get_authorized_vishay_site_ids
- get_current_engineer_profile
- shared.js
- diagram.js
- inspect_db_metadata.py
- missed_schedule_service.py
- test_phase5fb_transfer_backend.py
- test_staging_database_guard.py
- alembic_fresh_rds/env.py
- EngineersPage.tsx
- make-posters.mjs
- scenes/lib.js
- photos.mjs
- export_engineer_credentials
- test_phase5e_site_access.py
- delete_request_service.py
- useCompany
- FreshRdsInfrastructureTests
- compilerOptions
- MissedSchedulesPage.tsx
- test_f0_migration.py
- compilerOptions
- engineer_status_change_requests.py
- TestPaginationAndPerformance
- WorldMapDistribution.tsx
- App.tsx
- clamp
- SharePointServiceError
- test_fresh_rds_schema_migrations.py
- .oxlintrc.json
- Settings
- is_main_admin
- tsconfig.json
- vercel.json
- consistency.mjs
- pathlib
- shader
- icons.mjs
- test_phase5g2_upload_security.py
- dotted-globe/effect.js
- build.js
- useVisa.ts
- AST
- test_f0_2_env_compatibility.py
- _Rows
- User
- schemas/schedule.py
- get_accessible_site_ids
- start.mjs
- unittest
- fx.js
- copy-lint.mjs
- update_my_skill
- photo.js
- gate.mjs
- bake.mjs
- ref_node_fs
- moments.mjs
- delete_existing_deployment_diary
- duotone-grade/effect.js
- print3d.js
- perf.mjs
- split-reveal/object.js
- kit.js
- _demo/shoot.mjs
- ui.js
- rng
- loop
- scripts/shoot.mjs
- backgrounds/check.mjs
- effects.mjs
- mountPrint
- system.js
- moments/lib.js
- layout/check.mjs
- mount
- mount
- runWidth
- motion.js
- norm
- ion_skill_service.py
- soft-light-bars/effect.js
- photoGL
- sleep
- create_deployment_diary
- test_phase5g1_remaining_site_isolation.py
- deal.mjs
- test_vishay_engineer_directory.py
- pathlib
- product-render/auto.js
- withLoop
- refsOf
- stage
- mountProduct
- bakeDraw
- line-engraving/effect.js
- test_vishay_schedule_workflow.py
- layout.js
- test_engineer_photo.py
- block
- product-turntable/object.js
- f0_core_fresh_schema.py
- halftone-screen/effect.js
- ruled-grounds/effect.js
- dotOf
- init
- applyFlags
- gradient-mesh/effect.js
- s
- painterly-landscape/effect.js
- get_weekly_review_summary
- film-light-leak/effect.js
- god-rays/effect.js
- prism-dispersion/effect.js
- browserChecks
- _scenes/auto.js
- staticChecks
- aurora-curtains/effect.js
- silk-folds/effect.js
- print-globe/object.js
- opt
- _print-core/auto.js
- validate_phone_val
- picture-develops/moment.js
- useSkills.ts
- read_root
- runSweep
- photo-chapters/moment.js
- chat/fragment.js
- word-highlight/moment.js
- { color, normalizePalette, readPalette, GLSL_LIB }
- shaderLint
- pick.js
- routers/reports.py
- die
- check_startup_side_effects.py
- alembic/env.py
- register_report_ownership
- 0001_add_engineer_account_fields.py
- f1_tenant_settings.py
- f2_operational.py
- f3_audit_requests.py
- f4_ion_upload.py
- f6_engineer_site_transfer.py

## God Nodes (most connected - your core abstractions)
1. `User` - 218 edges
2. `Engineer` - 161 edges
3. `lib()` - 148 edges
4. `Company` - 125 edges
5. `enforce_company_isolation()` - 97 edges
6. `react` - 91 edges
7. `useCompany()` - 90 edges
8. `useAuth()` - 84 edges
9. `Schedule` - 77 edges
10. `Button()` - 75 edges

## Surprising Connections (you probably didn't know these)
- `test_deployment_diary_flow()` --uses--> `Engineer`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/engineer.py
- `test_deployment_diary_flow()` --uses--> `Company`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/company.py
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryCreate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryUpdate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py
- `test_company_theme_api()` --uses--> `User`  [INFERRED]
  scratch/test_company_theme.py → backend/app/models/user.py

## Import Cycles
- 2-file cycle: `src/context/CompanyContext.tsx -> src/services/company.ts -> src/context/CompanyContext.tsx`

## Communities (244 total, 99 thin omitted)

### Community 0 - "EngineerProfilePage.tsx"
Cohesion: 0.11
Nodes (60): AddPerformanceModal(), EmptyState(), EngineerPhotoUploadModal(), EngineerPhotoUploadModalProps, GlobalSearch(), GlobalSearchProps, TableSkeleton(), Column (+52 more)

### Community 1 - "engineers.py"
Cohesion: 0.03
Nodes (71): generate_engineer_report_summary(), complete_engineer_training(), create_engineer(), create_engineer_leave(), create_engineer_schedule(), create_engineer_skill(), create_engineer_visa(), delete_existing_engineer() (+63 more)

### Community 2 - "ClientPortalPage.tsx"
Cohesion: 0.07
Nodes (49): ClientCompanyDetailModal(), ClientCompanyDetailModalProps, ClientCompanyShowcase(), ClientCompanyShowcaseProps, ClientDeploymentSection(), ClientDeploymentSectionProps, ClientExpertiseSection(), ClientExpertiseSectionProps (+41 more)

### Community 3 - "UploadPage.tsx"
Cohesion: 0.09
Nodes (28): dependencies, axios@^1.8.2, clsx@^2.1.1, framer-motion@^12.4.10, lucide-react@^0.479.0, react@^18.3.1, react-dom@^18.3.1, react-router-dom@^7.3.0 (+20 more)

### Community 4 - "EngineerIonSkillMatrixTab.tsx"
Cohesion: 0.05
Nodes (88): allowScripts, esbuild@0.25.12, devDependencies, autoprefixer@^10.4.20, postcss@^8.5.3, tailwindcss@^3.4.17, @types/node@^22.13.10, @types/react@^18.3.18 (+80 more)

### Community 5 - "list_ion_experiences"
Cohesion: 0.12
Nodes (9): create_ion_experience(), get_company_ion_skills_summary(), get_engineer_current_skills(), get_engineer_skills_history(), get_single_ion_experience(), list_ion_experiences(), list_ion_tools(), update_ion_experience() (+1 more)

### Community 6 - "request_engineer_deletion"
Cohesion: 0.18
Nodes (7): approve_deletion_request(), list_engineer_deletion_requests(), reject_deletion_request(), request_engineer_deletion(), EngineerDeletionRequestCreate, EngineerDeletionRequestResponse, EngineerDeletionRequestReview

### Community 7 - "test_f0_4c_silent_noop.py"
Cohesion: 0.16
Nodes (4): _Connection, FreshRdsSilentNoopTests, _load_pure_environment_namespace(), _Rows

### Community 8 - "index.ts"
Cohesion: 0.06
Nodes (47): useCreateLeave(), useDeleteLeave(), useLeaveDetail(), useUpdateLeave(), useReviewTierProgression(), useTierProgressionTasks(), useWeeklyReview(), WeeklyReviewPage() (+39 more)

### Community 9 - "client_service.py"
Cohesion: 0.08
Nodes (41): get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_expertise(), get_client_geography(), get_client_overview(), get_client_workforce(), ClientAuthorizedCompany (+33 more)

### Community 10 - "dashboard_service.py"
Cohesion: 0.10
Nodes (17): check_settings_admin(), get_company_settings_by_id(), get_current_user_company_settings(), resolve_effective_company_id(), update_settings(), CompanySettingsResponse, CompanySettingsUpdateRequest, ActionChecklistItem (+9 more)

### Community 11 - "upload.py"
Cohesion: 0.13
Nodes (18): BulkUpload, bulk_upload(), clean_val(), norm_date(), norm_str(), norm_uuid(), parse_boolean(), parse_date() (+10 more)

### Community 12 - "routers/visa.py"
Cohesion: 0.11
Nodes (11): delete_existing_visa(), read_visas(), update_existing_visa(), update_visa_comment_status(), UserOwnerSummary, VisaCommentStatusUpdate, VisaUpdate, delete_visa() (+3 more)

### Community 13 - "CompanyContext.tsx"
Cohesion: 0.07
Nodes (50): EngineerIndividualReportViewProps, applyEngineerTheme(), applyThemePreset(), AXCELIS_CCS_THEME, AXCELIS_THEME, COMPANY_IDENTIFIER_THEME_MAP, COMPANY_THEMES, CompanyTheme (+42 more)

### Community 14 - "company_theme_service.py"
Cohesion: 0.08
Nodes (20): CompanyThemeSettings, create_company_endpoint(), delete_company_endpoint(), read_companies(), update_company_endpoint(), update_company_theme(), CompanyCreate, CompanyUpdate (+12 more)

### Community 15 - "IonSkillAssessment"
Cohesion: 0.15
Nodes (14): IonSkillAssessment, IonSkillExperience, IonSkillTool, create_experience(), delete_assessment(), delete_experience(), get_all_engineers_summary(), get_engineer_current_summary() (+6 more)

### Community 17 - "typing"
Cohesion: 0.05
Nodes (54): get_db(), global_exception_handler(), get_accessible_companies(), get_me(), login(), logout(), refresh(), get_dashboard() (+46 more)

### Community 18 - "lib"
Cohesion: 0.06
Nodes (135): lib(), add(), arrive(), audit(), backdrop(), barRoot(), beneath(), bordered() (+127 more)

### Community 19 - "log_audit"
Cohesion: 0.05
Nodes (29): create_user_admin(), get_admin_overview(), get_all_users(), update_user_admin(), get_audit_logs(), batch_provision_and_export_credentials(), generate_temporary_password(), verify_password() (+21 more)

### Community 20 - "test_engineer_matching.py"
Cohesion: 0.13
Nodes (14): EngineerMatchItem, EngineerMatchRequest, EngineerMatchResponse, evaluate_engineer_match(), match_engineers(), normalize_country(), resolve_taxonomy(), test_match_engineers_service_tenant_isolation_and_overlap() (+6 more)

### Community 21 - "users.py"
Cohesion: 0.15
Nodes (17): check_global_admin(), create_new_user(), delete_user_account(), get_all_users(), get_current_user_profile(), update_current_user_profile(), update_user_details(), CompanySummary (+9 more)

### Community 22 - "SiteAccessPage.tsx"
Cohesion: 0.30
Nodes (12): ADMIN_ROLES, responseStatus(), SiteAccessPage(), EligibleSiteAccessUser, getEligibleSiteAccessUsers(), getSiteAccess(), grantSiteAccess(), revokeSiteAccess() (+4 more)

### Community 23 - "useEngineerSelfService.ts"
Cohesion: 0.08
Nodes (63): AddPerformanceModalProps, ErrorState(), ErrorStateProps, CardSkeleton(), LoadingSkeletonProps, NotificationToastContainer(), DeploymentDiarySection(), DeploymentDiarySectionProps (+55 more)

### Community 24 - "get_authorized_vishay_site_ids"
Cohesion: 0.12
Nodes (10): delete_existing_performance(), read_performances(), update_existing_performance(), PerformanceUpdate, create_performance(), delete_performance(), get_engineer_performance(), get_performance_paginated() (+2 more)

### Community 25 - "get_current_engineer_profile"
Cohesion: 0.12
Nodes (12): create_my_pto_request(), create_my_skill(), get_current_engineer_profile(), get_my_current_schedule(), get_my_leaves(), get_my_next_schedule(), get_my_performance(), get_my_profile() (+4 more)

### Community 26 - "shared.js"
Cohesion: 0.06
Nodes (93): init(), PARAMS, init(), PARAMS, DATA, FULL, init(), MONTHS (+85 more)

### Community 27 - "diagram.js"
Cohesion: 0.05
Nodes (46): api, auto(), axesOf(), CAPS, clamp(), cleanName(), Diagram, ease() (+38 more)

### Community 29 - "inspect_db_metadata.py"
Cohesion: 0.06
Nodes (45): _approved_query(), _collect_aggregates(), _collect_alembic_version(), _collect_constraints(), _collect_indexes(), _collect_presence(), _collect_tables_and_columns(), _column_present() (+37 more)

### Community 30 - "missed_schedule_service.py"
Cohesion: 0.08
Nodes (19): MissedScheduleCreate, MissedScheduleResponse, MissedScheduleUpdate, TravelCreate, TravelResponse, TravelUpdate, apply_vishay_schedule_site_scope(), create_missed_schedule() (+11 more)

### Community 31 - "test_phase5fb_transfer_backend.py"
Cohesion: 0.07
Nodes (34): approve_transfer_request(), cancel_transfer_request(), create_transfer_request(), get_transfer_request(), list_transfer_requests(), reject_transfer_request(), change_site_access(), create_site_access() (+26 more)

### Community 32 - "test_staging_database_guard.py"
Cohesion: 0.25
Nodes (15): verify_local_staging_database(), create_mock_session(), test_batch_provision_service_rejects_supabase_unconditionally(), test_export_endpoint_rejects_supabase_database_via_client(), test_guard_allows_valid_local_staging_ipv6(), test_guard_allows_valid_local_staging_localhost(), test_guard_allows_valid_local_staging_socket(), test_guard_rejects_arbitrary_remote_host() (+7 more)

### Community 33 - "alembic_fresh_rds/env.py"
Cohesion: 0.07
Nodes (33): _all_script_revisions(), _catalog_inventory(), _fresh_upgrade_steps(), FreshRdsConfigurationError, FreshRdsTarget, load_target_configuration(), _migration_attributes(), _normalize_attnums() (+25 more)

### Community 34 - "EngineersPage.tsx"
Cohesion: 0.09
Nodes (42): COUNTRY_OPTIONS, FAMILIES_BY_PROCESS, FindEngineerMatchDrawer(), FindEngineerMatchDrawerProps, PROCESS_OPTIONS, PRODUCTS_BY_FAMILY, SearchableMultiSelect(), SearchableMultiSelectOption (+34 more)

### Community 35 - "make-posters.mjs"
Cohesion: 0.11
Nodes (14): args, child, guard, here, kill(), MIME, opt(), portFile (+6 more)

### Community 36 - "scenes/lib.js"
Cohesion: 0.08
Nodes (49): destroy(), cloudCanvas(), mount(), mount(), mount(), mount(), mount(), mount() (+41 more)

### Community 37 - "photos.mjs"
Cohesion: 0.06
Nodes (69): ALIAS, argv, byId, cmdPath(), craftFits(), craftOf(), CRAFTS, credit() (+61 more)

### Community 38 - "export_engineer_credentials"
Cohesion: 0.15
Nodes (7): check_main_admin(), create_user(), export_engineer_credentials(), get_admin_overview(), get_audit_logs(), list_users(), update_user()

### Community 39 - "test_phase5e_site_access.py"
Cohesion: 0.13
Nodes (8): test_client_and_viewer_cannot_inspect_assignments(), test_delete_site_access_removes_assignment(), delete(), test_eligible_user_query_requires_active_vishay_association(), test_listing_is_server_scoped_and_returns_assignment_details(), test_site_access_scope_allows_manager_and_explicit_operations_roles(), test_site_access_scope_rejects_site_outside_authorized_scope(), user()

### Community 40 - "delete_request_service.py"
Cohesion: 0.23
Nodes (12): DeleteRequest, create_delete_request(), DeleteRequestCreate, DeleteRequestResponse, Config, DeleteRequestReview, approve_delete_request(), create_delete_request() (+4 more)

### Community 41 - "useCompany"
Cohesion: 0.08
Nodes (46): StatCard(), StatCardProps, Header(), HeaderProps, CompanyThemeSection(), CompanyThemeSectionProps, useCompany(), isVishayCompany() (+38 more)

### Community 42 - "FreshRdsInfrastructureTests"
Cohesion: 0.09
Nodes (3): _CatalogConnection, FreshRdsInfrastructureTests, _load_pure_environment_namespace()

### Community 43 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 44 - "MissedSchedulesPage.tsx"
Cohesion: 0.08
Nodes (48): ScheduleCommentsCardProps, useCreateMissedSchedule(), useDeleteMissedSchedule(), useMissedSchedules(), useUpdateMissedSchedule(), usePerformanceDetail(), useMarkScheduleCommentAddressed(), useScheduleDetail() (+40 more)

### Community 46 - "test_f0_migration.py"
Cohesion: 0.32
Nodes (5): _calls(), _columns(), F0MigrationTests, _literal(), _tree()

### Community 47 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 48 - "engineer_status_change_requests.py"
Cohesion: 0.17
Nodes (13): EngineerStatusChangeRequest, approve_status_change_request(), list_engineer_status_change_requests(), reject_status_change_request(), request_engineer_status_change(), EngineerStatusChangeRequestCreate, EngineerStatusChangeRequestResponse, EngineerStatusChangeRequestReview (+5 more)

### Community 50 - "WorldMapDistribution.tsx"
Cohesion: 0.21
Nodes (14): ClientWorldMap(), ClientWorldMapProps, getPathBounds(), getPathBounds(), WorldMapDistribution(), WorldMapDistributionProps, CountrySvgPath, WORLD_MAP_PATHS (+6 more)

### Community 51 - "App.tsx"
Cohesion: 0.07
Nodes (54): framer-motion, lucide-react, react, react-router-dom, App(), queryClient, ClientHeaderProps, EmptyStateProps (+46 more)

### Community 53 - "clamp"
Cohesion: 0.19
Nodes (20): clamp(), cssHex(), filmicInv(), filmicJs(), fromOklab(), gam22(), groundPalette(), hexRgb() (+12 more)

### Community 56 - "test_fresh_rds_schema_migrations.py"
Cohesion: 0.33
Nodes (5): _calls(), _columns_and_fks(), _files_by_tree(), FreshRdsSchemaMigrationTests, _literal()

### Community 58 - ".oxlintrc.json"
Cohesion: 0.33
Nodes (5): plugins, rules, react/only-export-components, react/rules-of-hooks, $schema

### Community 61 - "is_main_admin"
Cohesion: 0.10
Nodes (51): CompanySite, EngineerSiteTransferRequest, FabWaferCapability, UserSiteAccess, get_company_theme(), get_upload_detail(), get_upload_history(), EngineerSiteTransferRequestResponse (+43 more)

### Community 67 - "consistency.mjs"
Cohesion: 0.03
Nodes (56): argv, asJson, AUDIENCE, BANNED, BUSY_EDGE, BUSY_RNG, CATEGORY, CHECKS (+48 more)

### Community 68 - "pathlib"
Cohesion: 0.31
Nodes (3): B4B073DeletionWorkflowTests, _function_source(), _read()

### Community 69 - "shader"
Cohesion: 0.06
Nodes (56): mount(), params, tones(), uniforms(), mount(), params, tones(), uniforms() (+48 more)

### Community 70 - "icons.mjs"
Cohesion: 0.08
Nodes (54): ALIAS, argv, CACHE, checkCmd(), clean(), colours(), contentBox(), fetchCached() (+46 more)

### Community 71 - "test_phase5g2_upload_security.py"
Cohesion: 0.19
Nodes (11): map_engineer_header(), normalize_header(), _upload_row_value(), validate_vishay_upload_rows(), FakeDb, test_cross_company_and_invalid_schedule_references_are_rejected(), test_inactive_site_reference_is_rejected(), test_two_authorized_sites_are_allowed() (+3 more)

### Community 72 - "dotted-globe/effect.js"
Cohesion: 0.08
Nodes (55): CITIES, earthSampler(), easeInOut(), easeOut(), fib(), hueIn(), LAKES, LAND (+47 more)

### Community 73 - "build.js"
Cohesion: 0.08
Nodes (50): add(), AXES, axisAngle(), axisOf(), build(), BUILTIN, checkSpec(), colorOf() (+42 more)

### Community 74 - "useVisa.ts"
Cohesion: 0.23
Nodes (20): useCreateVisa(), useDeleteVisa(), useExpiringVisas(), useProgressiveVisa(), useRenewVisa(), useUpdateVisa(), useUpdateVisaCommentStatus(), useVisaDetail() (+12 more)

### Community 75 - "AST"
Cohesion: 0.15
Nodes (8): _all_field_foreign_keys(), B4B07SourceConsistencyTests, _field_foreign_keys(), _foreign_keys(), _read(), EngineerLevelAlignmentTests, _migration_level_length(), _string_length()

### Community 80 - "test_f0_2_env_compatibility.py"
Cohesion: 0.21
Nodes (3): FreshRdsEnvironmentCompatibilityTests, execute(), _without_execution_entrypoint()

### Community 82 - "_Rows"
Cohesion: 0.12
Nodes (3): _IdentityConnection, _Rows, _sha256()

### Community 84 - "User"
Cohesion: 0.07
Nodes (71): Base, run_migration(), migrate_multitenant(), run_migrations(), AuditLog, Company, CompanySettings, DeploymentDiary (+63 more)

### Community 85 - "schemas/schedule.py"
Cohesion: 0.14
Nodes (11): ScheduleCreate, ScheduleUpdate, complete_engineer_training_workflow(), validate_schedule_readiness_and_mobility(), create_schedule(), delete_schedule(), get_engineer_schedules(), get_schedule_readiness() (+3 more)

### Community 86 - "get_accessible_site_ids"
Cohesion: 0.24
Nodes (6): _FakeDb, _ScalarResult, test_client_and_viewer_are_read_only_company_wide_for_vishay(), test_explicit_access_requires_active_write_row_for_write_scope(), test_manager_gets_all_active_vishay_sites_without_site_rows(), _user()

### Community 87 - "start.mjs"
Cohesion: 0.05
Nodes (45): ALIAS, allTypes, args, axisOrder(), axisVal(), block(), buttonInk(), dealTypes() (+37 more)

### Community 95 - "fx.js"
Cohesion: 0.07
Nodes (45): BASE_UNIFORMS, CALM_SPOTS, clamp(), compose(), cssToHex(), DEFAULT_PALETTE, enforceBudget(), FOCAL (+37 more)

### Community 96 - "copy-lint.mjs"
Cohesion: 0.07
Nodes (47): APART, args, attrOf(), BLOCK, brandsOf(), CAST, CAST_CO, clip() (+39 more)

### Community 98 - "update_my_skill"
Cohesion: 0.13
Nodes (6): ContactUpdatePayload, delete_my_skill(), update_my_contact_info(), update_my_schedule_comments(), update_my_skill(), update_my_visa_comments()

### Community 112 - "photo.js"
Cohesion: 0.06
Nodes (43): FLAT, inks(), mount(), params, analyse(), analyses, BASE, bestSrc() (+35 more)

### Community 113 - "gate.mjs"
Cohesion: 0.05
Nodes (37): args, base, children, dot, FAMILY, files, fp, gateDir (+29 more)

### Community 114 - "bake.mjs"
Cohesion: 0.07
Nodes (38): addRing(), area(), args, bb, BOX, chains(), clipLine(), clipRing() (+30 more)

### Community 115 - "ref_node_fs"
Cohesion: 0.06
Nodes (26): DARK, deal(), FLAT_TYPES, HERE, OWN_LOUD, random(), roleOf(), strHash() (+18 more)

### Community 116 - "moments.mjs"
Cohesion: 0.09
Nodes (35): auditPage(), buildIndex(), cmdCheck(), cmdGallery(), cmdList(), cmdPick(), cmdServe(), cmdSheet() (+27 more)

### Community 117 - "delete_existing_deployment_diary"
Cohesion: 0.13
Nodes (8): create_new_deployment_diary(), delete_existing_deployment_diary(), read_deployment_diaries(), read_single_deployment_diary(), update_existing_deployment_diary(), DeploymentDiaryCreate, DeploymentDiaryUpdate, test_deployment_diary_flow()

### Community 118 - "duotone-grade/effect.js"
Cohesion: 0.13
Nodes (36): calmMax(), clamp01(), coverScale(), finish(), guard(), hueDist(), isMuddy(), isViolet() (+28 more)

### Community 119 - "print3d.js"
Cohesion: 0.05
Nodes (42): EFFECT_LABEL, PAPERS, acquire(), atlas, CELL, colMajor(), COMMON_PARAMS, config (+34 more)

### Community 121 - "perf.mjs"
Cohesion: 0.08
Nodes (31): analyse(), args, B, child, count(), cpuSnap(), die(), exited (+23 more)

### Community 122 - "split-reveal/object.js"
Cohesion: 0.18
Nodes (29): DEFAULT_SEQUENCE, mount(), cutOut(), DEFAULT_PHOTO, lin(), LUT, mount(), build() (+21 more)

### Community 123 - "kit.js"
Cohesion: 0.08
Nodes (28): demo(), esc(), q, creditsLine(), photoCredit(), demo(), esc(), PALETTES (+20 more)

### Community 124 - "_demo/shoot.mjs"
Cohesion: 0.12
Nodes (31): argv, buildIndex(), chrome(), cmdMake(), cmdProbe(), cmdShoot(), COSTS, decodePNG() (+23 more)

### Community 125 - "ui.js"
Cohesion: 0.09
Nodes (30): addPause(), AGAIN, bakeQueue, BASE, boxes, boxOf(), cache, css (+22 more)

### Community 126 - "rng"
Cohesion: 0.14
Nodes (28): BAYER4, fallbackCSS(), hash2(), makeNoise(), mountAscii(), buildAtlas(), draw(), layout() (+20 more)

### Community 127 - "loop"
Cohesion: 0.10
Nodes (17): init(), init(), init(), init(), init(), init(), secs(), init() (+9 more)

### Community 128 - "scripts/shoot.mjs"
Cohesion: 0.09
Nodes (22): tilesMod, args, call(), child, defaultProfile(), guard, HEIGHTS, jumpTo() (+14 more)

### Community 129 - "backgrounds/check.mjs"
Cohesion: 0.08
Nodes (21): allIds, args, boxIds, by, child, defaultProfile(), fails, guard (+13 more)

### Community 130 - "effects.mjs"
Cohesion: 0.10
Nodes (26): args, buildIndex(), checkFilters(), commands, ENUMS, FX, gallery(), INDEX (+18 more)

### Community 131 - "mountPrint"
Cohesion: 0.18
Nodes (26): isDarkPaper(), mountPrint(), adapt(), advance(), applyNarrow(), ensureGlyphs(), fit(), frameEmpty() (+18 more)

### Community 132 - "system.js"
Cohesion: 0.14
Nodes (26): actionbar(), DAY_NAMES, DAYS, daySet(), faq(), forms(), glowOnHover(), GROUNDS (+18 more)

### Community 133 - "moments/lib.js"
Cohesion: 0.11
Nodes (14): clamp(), ease, phone(), reduced(), scrub(), still(), stillWhy(), BASE (+6 more)

### Community 134 - "layout/check.mjs"
Cohesion: 0.09
Nodes (19): args, child, chrome, defaultProfile(), guard, here, { heroes }, kill() (+11 more)

### Community 135 - "mount"
Cohesion: 0.15
Nodes (21): config, lifecycle(), loop(), sync(), makeGL(), makeNoise(), mount(), applyMask() (+13 more)

### Community 136 - "mount"
Cohesion: 0.19
Nodes (22): makeLayer(), mount(), calmAt(), colours(), count(), draw(), drawGrid(), drawPulse() (+14 more)

### Community 137 - "runWidth"
Cohesion: 0.12
Nodes (21): auditFindings(), clusterLooks(), extrasFindings(), groupLike(), groupSame(), invertedLook(), isLocal(), lookName() (+13 more)

### Community 139 - "motion.js"
Cohesion: 0.19
Nodes (19): boxOf(), counts(), enter(), enterSteps(), fontsIn(), hostOf(), init(), jump() (+11 more)

### Community 140 - "norm"
Cohesion: 0.15
Nodes (18): addressMod, areaMod, basicsMod, CDP, copyChecks(), copyTerms(), holds(), holdsAny() (+10 more)

### Community 141 - "ion_skill_service.py"
Cohesion: 0.28
Nodes (10): IonEngineerCurrentSkillItem, IonEngineerSkillSummaryResponse, IonSkillAssessmentCreateItem, IonSkillAssessmentResponse, IonSkillAssessmentUpdateItem, IonSkillExperienceCreate, IonSkillExperienceResponse, IonSkillExperienceUpdate (+2 more)

### Community 142 - "soft-light-bars/effect.js"
Cohesion: 0.24
Nodes (19): alpha(), banned(), blendsClean(), companion(), darkLight(), fallback(), guard(), hueGap() (+11 more)

### Community 143 - "photoGL"
Cohesion: 0.20
Nodes (18): mount(), params, makeTexture(), photoGL(), adapt(), bindTextures(), draw(), finish() (+10 more)

### Community 144 - "sleep"
Cohesion: 0.22
Nodes (14): cropTo(), deadIoPass(), glFallbackPass(), hiddenNow(), hiddenWalk(), lose(), narrowPass(), reducedPass() (+6 more)

### Community 145 - "create_deployment_diary"
Cohesion: 0.16
Nodes (7): create_deployment_diary(), delete_deployment_diary(), enrich_diary_metadata(), get_active_schedules_for_engineer(), get_deployment_diaries(), get_deployment_diary_by_id(), update_deployment_diary()

### Community 146 - "test_phase5g1_remaining_site_isolation.py"
Cohesion: 0.48
Nodes (5): read(), test_admin_restrictions_remain_explicit(), test_engineer_and_schedule_record_guards_cover_remaining_detail_mutations(), test_remaining_list_and_aggregate_layers_use_site_scope(), test_sensitive_router_paths_resolve_authoritative_scope_or_write_guard()

### Community 147 - "deal.mjs"
Cohesion: 0.15
Nodes (16): args, darkIds(), dealOnce(), draw(), fits(), HAS, here, hero (+8 more)

### Community 148 - "test_vishay_engineer_directory.py"
Cohesion: 0.22
Nodes (6): get_engineers_paginated(), _CapturingDb, _EmptyResult, _query(), test_company_wide_vishay_directory_includes_unassigned_engineers(), test_site_scoped_vishay_directory_does_not_expand_to_unassigned_engineers()

### Community 149 - "pathlib"
Cohesion: 0.14
Nodes (5): read(), test_directory_sends_assigned_fab_and_supports_unassigned_filter(), test_engineer_schema_reuses_primary_site_id(), test_non_vishay_creation_path_remains_conditional(), test_vishay_creation_requires_server_validated_site()

### Community 150 - "product-render/auto.js"
Cohesion: 0.19
Nodes (15): apply(), ATTRS, cache, claimed, json(), mountAll(), optsOf(), placeOf() (+7 more)

### Community 151 - "withLoop"
Cohesion: 0.20
Nodes (10): init(), init(), DATA, init(), PREV, isStill(), withLoop(), init() (+2 more)

### Community 152 - "refsOf"
Cohesion: 0.22
Nodes (9): attrs(), cssRefs(), jsRefs(), kindOf(), local(), metas(), refsOf(), stripRef() (+1 more)

### Community 153 - "stage"
Cohesion: 0.33
Nodes (13): renderScale(), hasWebGL(), reducedMotion(), stage(), draw(), fallBack(), fit(), flatFrame() (+5 more)

### Community 154 - "mountProduct"
Cohesion: 0.31
Nodes (15): mountProduct(), clearInner(), done(), layout(), measureStill(), mountLive(), palette(), renderStill() (+7 more)

### Community 155 - "bakeDraw"
Cohesion: 0.22
Nodes (14): bakeDpr(), bakeDraw(), bakeOne(), grounds(), groundSpec(), liveOn(), mountAt(), nextBake() (+6 more)

### Community 156 - "line-engraving/effect.js"
Cohesion: 0.32
Nodes (12): resolveParams(), clamp(), f1(), fallback(), holdStill(), inkOf(), layout(), lin() (+4 more)

### Community 157 - "test_vishay_schedule_workflow.py"
Cohesion: 0.20
Nodes (3): _CapturingDb, _EmptyRows, test_schedule_listing_applies_site_filter_before_pagination()

### Community 158 - "layout.js"
Cohesion: 0.37
Nodes (12): collage(), film(), init(), letters(), liveWord(), lockLines(), other(), phone() (+4 more)

### Community 159 - "test_engineer_photo.py"
Cohesion: 0.23
Nodes (7): SharePointServiceError, get_auth_token(), test_upload_photo_cross_company_rejection(), test_upload_photo_invalid_file_format(), test_upload_photo_oversized_file(), test_upload_photo_sharepoint_failure_rolls_back(), test_upload_photo_success_updates_db_and_audit()

### Community 160 - "block"
Cohesion: 0.21
Nodes (14): allow(), applyWaivers(), block(), errorReason(), guard, killTree(), readJson(), readLedger() (+6 more)

### Community 161 - "product-turntable/object.js"
Cohesion: 0.21
Nodes (11): CAM, cross(), dot(), fitCamera(), FORMS, LABELS, NAMES, norm() (+3 more)

### Community 164 - "halftone-screen/effect.js"
Cohesion: 0.38
Nodes (10): clamp(), f1(), fallback(), inks(), layout(), lin(), mount(), params (+2 more)

### Community 165 - "ruled-grounds/effect.js"
Cohesion: 0.38
Nodes (10): clean(), fallback(), geometry(), inBand(), lightAt(), mount(), params, step() (+2 more)

### Community 166 - "dotOf"
Cohesion: 0.47
Nodes (6): activeIn(), below(), dotOf(), findProject(), lastTouch(), unarmedPage()

### Community 167 - "init"
Cohesion: 0.18
Nodes (5): init(), init(), done(), init(), POINTER_SVG

### Community 168 - "applyFlags"
Cohesion: 0.40
Nodes (6): applyFlags(), fileAt(), findPage(), isUrl(), kindArg(), slash()

### Community 169 - "gradient-mesh/effect.js"
Cohesion: 0.33
Nodes (9): ADD, at(), DEAL, L(), mount(), params, sat(), tones() (+1 more)

### Community 171 - "painterly-landscape/effect.js"
Cohesion: 0.42
Nodes (8): at(), grainLayer(), L(), mount(), params, sat(), tones(), uniforms()

### Community 172 - "get_weekly_review_summary"
Cohesion: 0.06
Nodes (18): get_tier_progression_tasks(), review_tier_progression_task(), get_weekly_review(), ReviewTaskBase, ReviewTaskCreate, ReviewTaskResponse, ReviewTaskReview, MissingFeedbackItem (+10 more)

### Community 173 - "film-light-leak/effect.js"
Cohesion: 0.50
Nodes (7): guard(), isWarm(), mount(), params, pickEdge(), tones(), uniforms()

### Community 174 - "god-rays/effect.js"
Cohesion: 0.50
Nodes (7): aim(), fits(), mount(), params, tones(), uniforms(), warm()

### Community 175 - "prism-dispersion/effect.js"
Cohesion: 0.50
Nodes (7): hd(), layout(), mount(), params, spectrumCentre(), tones(), uniforms()

### Community 176 - "browserChecks"
Cohesion: 0.40
Nodes (6): browserChecks(), copyChecks(), errLine(), left(), parseJson(), rmProfile()

### Community 177 - "_scenes/auto.js"
Cohesion: 0.36
Nodes (7): claimed, IDS, json(), LOOPING, mountAll(), scenes, srcOf()

### Community 178 - "staticChecks"
Cohesion: 0.40
Nodes (6): codeOnly(), hashOf(), kitIndex(), kitTwin(), norm(), staticChecks()

### Community 179 - "aurora-curtains/effect.js"
Cohesion: 0.52
Nodes (6): at(), L(), mount(), params, tones(), uniforms()

### Community 180 - "silk-folds/effect.js"
Cohesion: 0.52
Nodes (6): cool(), mount(), params, sheenTurn(), tones(), uniforms()

### Community 182 - "opt"
Cohesion: 0.33
Nodes (6): freshProfile(), inProject(), opt(), profileBase(), roundsArg(), str()

### Community 183 - "_print-core/auto.js"
Cohesion: 0.47
Nodes (5): claimed, json(), mountAll(), placeOf(), prints

### Community 188 - "useSkills.ts"
Cohesion: 0.32
Nodes (12): useCreateSkill(), useDeleteSkill(), useEngineerSkills(), useSkillDetail(), useUpdateSkill(), createSkill(), deleteSkill(), getEngineerSkills() (+4 more)

### Community 191 - "runSweep"
Cohesion: 0.67
Nodes (4): bySev(), clean(), lostFindings(), runSweep()

### Community 212 - "shaderLint"
Cohesion: 0.50
Nodes (4): glslIn(), isGLSL(), lintGLSL(), shaderLint()

### Community 213 - "pick.js"
Cohesion: 0.28
Nodes (12): clashes(), dealable(), filterEffects(), fitsKind(), kindOf(), KINDS, parseSlot(), pick() (+4 more)

### Community 217 - "routers/reports.py"
Cohesion: 0.07
Nodes (34): read_company_operational_alerts(), read_engineer_operational_alerts(), read_schedule_operational_alerts(), check_not_engineer(), export_report_csv(), read_category_report(), read_deployments_by_country_report(), read_escalations_report() (+26 more)

### Community 231 - "die"
Cohesion: 0.27
Nodes (9): CDP, die(), findChrome(), inProject(), launch(), perf(), serve(), shot() (+1 more)

### Community 232 - "check_startup_side_effects.py"
Cohesion: 0.31
Nodes (4): main(), _module_level_nodes(), visit(), _terminal_name()

### Community 233 - "alembic/env.py"
Cohesion: 0.47
Nodes (3): get_safe_database_url(), run_migrations_offline(), run_migrations_online()

### Community 234 - "register_report_ownership"
Cohesion: 0.40
Nodes (5): register_report_ownership(), _report_metadata_path(), report_setup(), test_authorized_report_download_and_owner_enforcement(), test_report_site_scope_tampering_and_expiry_are_rejected()

## Knowledge Gaps
- **1 isolated node(s):** `{ color, normalizePalette, readPalette, GLSL_LIB }`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1499 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **99 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `lib()` connect `lib` to `consistency.mjs`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Are the 113 inferred relationships involving `User` (e.g. with `migrate_multitenant()` and `check_main_admin()`) actually correct?**
  _`User` has 113 INFERRED edges - model-reasoned connections that need verification._
- **What connects `{ color, normalizePalette, readPalette, GLSL_LIB }` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `EngineerProfilePage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.10895061728395061 - nodes in this community are weakly interconnected._
- **Why does `User` connect `User` to `engineers.py`, `list_ion_experiences`, `request_engineer_deletion`, `client_service.py`, `dashboard_service.py`, `upload.py`, `ion_skill_service.py`, `company_theme_service.py`, `IonSkillAssessment`, `typing`, `log_audit`, `users.py`, `get_current_engineer_profile`, `test_phase5fb_transfer_backend.py`, `test_engineer_photo.py`, `test_staging_database_guard.py`, `export_engineer_credentials`, `delete_request_service.py`, `engineer_status_change_requests.py`, `TestPaginationAndPerformance`, `test_engineer_search_advanced.py`, `is_main_admin`, `routers/reports.py`, `update_my_skill`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._
- **Are the 49 inferred relationships involving `Engineer` (e.g. with `request_engineer_deletion()` and `generate_engineer_report_summary()`) actually correct?**
  _`Engineer` has 49 INFERRED edges - model-reasoned connections that need verification._
- **Should `engineers.py` be split into smaller, more focused modules?**
  _Cohesion score 0.031446540880503145 - nodes in this community are weakly interconnected._