# Graph Report - GFO  (2026-12-14)

## Corpus Check
- 641 files · ~1,360,532 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 100 file(s) not represented in the graph (top: .css 86, (none) 5, .example 3)

## Summary
- 5158 nodes · 16233 edges · 241 communities (152 shown, 89 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 746 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `40a71b8b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- EngineerProfilePage.tsx
- Session
- ClientPortalPage.tsx
- UploadPage.tsx
- EngineerIonSkillMatrixTab.tsx
- routers/leave.py
- delete_request_service.py
- test_f0_4c_silent_noop.py
- engineers.ts
- client_service.py
- typing
- upload.py
- delete_existing_visa
- CompanyContext.tsx
- company_theme_service.py
- IonSkillAssessment
- schedules.py
- package.json
- lib
- log_audit
- missed_schedule_service.py
- settings.py
- SiteAccessPage.tsx
- engineer_status_change_request_service.py
- schemas/review_task.py
- get_current_engineer_profile
- shared.js
- diagram.js
- get_engineer_and_verify
- inspect_db_metadata.py
- is_engineer_user
- test_phase5fb_transfer_backend.py
- test_staging_database_guard.py
- alembic_fresh_rds/env.py
- EngineersPage.tsx
- scenes/lib.js
- photos.mjs
- routers/travel.py
- sites.py
- engineer_site_transfer_requests.py
- react
- FreshRdsInfrastructureTests
- compilerOptions
- io
- test_f0_migration.py
- compilerOptions
- export_engineer_credentials
- TestPaginationAndPerformance
- ion_skill_service.py
- App.tsx
- clamp
- SharePointServiceError
- test_fresh_rds_schema_migrations.py
- .oxlintrc.json
- Settings
- engineer_site_transfer_service.py
- tsconfig.json
- vercel.json
- consistency.mjs
- pathlib
- shader
- icons.mjs
- index.ts
- dotted-globe/effect.js
- build.js
- get_company_operational_alerts
- AST
- test_f0_2_env_compatibility.py
- _Rows
- read_root
- engineer_service.py
- get_accessible_site_ids
- start.mjs
- unittest
- fx.js
- copy-lint.mjs
- test_vishay_engineer_directory.py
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
- site_access_service.py
- soft-light-bars/effect.js
- photoGL
- sleep
- create_deployment_diary
- pathlib
- deal.mjs
- validate_vishay_upload_rows
- product-render/auto.js
- withLoop
- refsOf
- stage
- mountProduct
- bakeDraw
- line-engraving/effect.js
- layout.js
- test_phase5e_site_access.py
- block
- product-turntable/object.js
- get_authorized_vishay_site_ids
- UUID
- halftone-screen/effect.js
- ruled-grounds/effect.js
- dotOf
- init
- applyFlags
- gradient-mesh/effect.js
- s
- painterly-landscape/effect.js
- get_tier_progression_tasks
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
- UUID
- get_weekly_review_summary
- picture-develops/moment.js
- skills.py
- useSkills.ts
- test_vishay_schedule_workflow.py
- runSweep
- photo-chapters/moment.js
- chat/fragment.js
- word-highlight/moment.js
- { color, normalizePalette, readPalette, GLSL_LIB }
- shaderLint
- scripts
- AuthContext.tsx
- check_startup_side_effects.py
- get_vishay_company_ids
- get_dashboard_metrics
- delete_existing_performance
- useLeaves.ts
- get_weekly_review
- alembic/env.py
- f0_core_fresh_schema.py
- 0001_add_engineer_account_fields.py
- schemas/reports.py
- f1_tenant_settings.py
- f2_operational.py
- f3_audit_requests.py
- f4_ion_upload.py
- f6_engineer_site_transfer.py

## God Nodes (most connected - your core abstractions)
1. `User` - 218 edges
2. `Engineer` - 158 edges
3. `lib()` - 148 edges
4. `Company` - 125 edges
5. `enforce_company_isolation()` - 97 edges
6. `react` - 91 edges
7. `useCompany()` - 90 edges
8. `useAuth()` - 84 edges
9. `Schedule` - 77 edges
10. `Button()` - 75 edges

## Surprising Connections (you probably didn't know these)
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryCreate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryUpdate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py
- `test_deployment_diary_flow()` --uses--> `Company`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/company.py
- `test_deployment_diary_flow()` --uses--> `Engineer`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/engineer.py
- `test_company_theme_api()` --uses--> `User`  [INFERRED]
  scratch/test_company_theme.py → backend/app/models/user.py

## Import Cycles
- 2-file cycle: `src/context/CompanyContext.tsx -> src/services/company.ts -> src/context/CompanyContext.tsx`

## Communities (241 total, 89 thin omitted)

### Community 0 - "EngineerProfilePage.tsx"
Cohesion: 0.11
Nodes (69): AddPerformanceModal(), EngineerPhotoUploadModal(), EngineerPhotoUploadModalProps, GlobalSearch(), GlobalSearchProps, TableSkeleton(), Column, Table() (+61 more)

### Community 1 - "Session"
Cohesion: 0.08
Nodes (25): complete_engineer_training(), create_engineer(), create_engineer_visa(), delete_existing_engineer(), get_engineer_photo(), match_engineers_endpoint(), read_engineer(), read_engineer_filter_options() (+17 more)

### Community 2 - "ClientPortalPage.tsx"
Cohesion: 0.05
Nodes (63): ClientCompanyDetailModal(), ClientCompanyDetailModalProps, ClientCompanyShowcase(), ClientCompanyShowcaseProps, ClientDeploymentSection(), ClientDeploymentSectionProps, ClientExpertiseSection(), ClientExpertiseSectionProps (+55 more)

### Community 3 - "UploadPage.tsx"
Cohesion: 0.12
Nodes (19): @tanstack/react-query, FileUpload(), useCategoryReport(), useReportsSummary(), useUploadHistory(), useUploadHistoryById(), getStatusBadgeColor(), UploadPage() (+11 more)

### Community 4 - "EngineerIonSkillMatrixTab.tsx"
Cohesion: 0.08
Nodes (60): react-dom@^18.3.1, react-dom, DeleteRequestModal(), DeleteRequestModalProps, EngineerIonSkillMatrixTab(), formatDateShort(), AssessmentDraft, IonAddEditExperienceModal() (+52 more)

### Community 5 - "routers/leave.py"
Cohesion: 0.09
Nodes (13): create_engineer_leave(), delete_existing_leave(), read_leaves(), update_existing_leave(), LeaveCreate, LeaveResponse, LeaveUpdate, enforce_write_permission() (+5 more)

### Community 6 - "delete_request_service.py"
Cohesion: 0.15
Nodes (16): DeleteRequest, EngineerDeletionRequest, approve_delete_request(), create_delete_request(), list_delete_requests(), reject_delete_request(), DeleteRequestCreate, DeleteRequestResponse (+8 more)

### Community 7 - "test_f0_4c_silent_noop.py"
Cohesion: 0.16
Nodes (4): _Connection, FreshRdsSilentNoopTests, _load_pure_environment_namespace(), _Rows

### Community 8 - "engineers.ts"
Cohesion: 0.07
Nodes (58): usePerformanceDetail(), useMarkScheduleCommentAddressed(), useScheduleDetail(), useSchedules, useUpdateScheduleCommentStatus(), useTravelDetail(), useExpiringVisas(), useProgressiveVisa() (+50 more)

### Community 9 - "client_service.py"
Cohesion: 0.08
Nodes (41): get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_expertise(), get_client_geography(), get_client_overview(), get_client_workforce(), ClientAuthorizedCompany (+33 more)

### Community 10 - "typing"
Cohesion: 0.11
Nodes (29): get_db(), global_exception_handler(), create_company_endpoint(), approve_deletion_request(), list_engineer_deletion_requests(), reject_deletion_request(), request_engineer_deletion(), require_manager_or_admin() (+21 more)

### Community 11 - "upload.py"
Cohesion: 0.11
Nodes (23): BulkUpload, bulk_upload(), clean_val(), get_upload_detail(), get_upload_history(), map_engineer_header(), norm_date(), norm_str() (+15 more)

### Community 12 - "delete_existing_visa"
Cohesion: 0.15
Nodes (7): delete_existing_visa(), read_visas(), update_existing_visa(), update_visa_comment_status(), delete_visa(), get_visa_paginated(), update_visa()

### Community 13 - "CompanyContext.tsx"
Cohesion: 0.06
Nodes (61): EngineerIndividualReportViewProps, CompanyThemeSection(), CompanyThemeSectionProps, applyEngineerTheme(), applyThemePreset(), AXCELIS_CCS_THEME, AXCELIS_THEME, COMPANY_IDENTIFIER_THEME_MAP (+53 more)

### Community 14 - "company_theme_service.py"
Cohesion: 0.08
Nodes (21): CompanyThemeSettings, delete_company_endpoint(), read_companies(), update_company_endpoint(), get_company_theme(), update_company_theme(), CompanyCreate, CompanyResponse (+13 more)

### Community 15 - "IonSkillAssessment"
Cohesion: 0.13
Nodes (14): IonSkillAssessment, IonSkillExperience, IonSkillTool, update_ion_experience(), create_experience(), delete_assessment(), delete_experience(), get_all_tools() (+6 more)

### Community 16 - "schedules.py"
Cohesion: 0.05
Nodes (36): create_schedule_missed_schedule(), create_schedule_performance(), create_schedule_travel(), delete_existing_schedule(), mark_schedule_comment_addressed(), read_schedule_missed_schedules(), read_schedule_performance(), read_schedule_readiness() (+28 more)

### Community 17 - "package.json"
Cohesion: 0.07
Nodes (39): allowScripts, esbuild@0.25.12, dependencies, axios@^1.8.2, clsx@^2.1.1, framer-motion@^12.4.10, lucide-react@^0.479.0, react@^18.3.1 (+31 more)

### Community 18 - "lib"
Cohesion: 0.06
Nodes (135): lib(), add(), arrive(), audit(), backdrop(), barRoot(), beneath(), bordered() (+127 more)

### Community 19 - "log_audit"
Cohesion: 0.05
Nodes (55): migrate_multitenant(), AuditLog, UserCompany, get_accessible_companies(), get_me(), login(), logout(), check_global_admin() (+47 more)

### Community 20 - "missed_schedule_service.py"
Cohesion: 0.08
Nodes (11): delete_existing_missed_schedule(), read_missed_schedules(), update_existing_missed_schedule(), MissedScheduleUpdate, apply_vishay_schedule_site_scope(), create_missed_schedule(), delete_missed_schedule(), get_engineer_missed_schedules() (+3 more)

### Community 21 - "settings.py"
Cohesion: 0.13
Nodes (8): check_settings_admin(), get_company_settings_by_id(), get_current_user_company_settings(), resolve_effective_company_id(), update_settings(), get_or_create_company_settings(), update_company_settings(), get_comp_settings()

### Community 22 - "SiteAccessPage.tsx"
Cohesion: 0.19
Nodes (18): isVishayCompany(), SiteContext, SiteContextValue, SiteProvider(), ADMIN_ROLES, responseStatus(), SiteAccessPage(), CompanySite (+10 more)

### Community 23 - "engineer_status_change_request_service.py"
Cohesion: 0.17
Nodes (13): EngineerStatusChangeRequest, approve_status_change_request(), list_engineer_status_change_requests(), reject_status_change_request(), request_engineer_status_change(), EngineerStatusChangeRequestCreate, EngineerStatusChangeRequestResponse, EngineerStatusChangeRequestReview (+5 more)

### Community 24 - "schemas/review_task.py"
Cohesion: 0.60
Nodes (3): ReviewTaskBase, ReviewTaskCreate, ReviewTaskReview

### Community 25 - "get_current_engineer_profile"
Cohesion: 0.08
Nodes (21): ContactUpdatePayload, create_my_pto_request(), create_my_skill(), delete_my_skill(), generate_engineer_report_summary(), get_current_engineer_profile(), get_my_current_schedule(), get_my_leaves() (+13 more)

### Community 26 - "shared.js"
Cohesion: 0.06
Nodes (93): init(), PARAMS, init(), PARAMS, DATA, FULL, init(), MONTHS (+85 more)

### Community 27 - "diagram.js"
Cohesion: 0.05
Nodes (46): api, auto(), axesOf(), CAPS, clamp(), cleanName(), Diagram, ease() (+38 more)

### Community 28 - "get_engineer_and_verify"
Cohesion: 0.24
Nodes (16): create_engineer_schedule(), update_existing_engineer(), enforce_engineer_self_service(), enforce_record_site_access(), get_engineer_and_verify(), get_leave_and_verify(), get_missed_schedule_and_verify(), get_performance_and_verify() (+8 more)

### Community 29 - "inspect_db_metadata.py"
Cohesion: 0.06
Nodes (45): _approved_query(), _collect_aggregates(), _collect_alembic_version(), _collect_constraints(), _collect_indexes(), _collect_presence(), _collect_tables_and_columns(), _column_present() (+37 more)

### Community 30 - "is_engineer_user"
Cohesion: 0.16
Nodes (10): create_ion_experience(), delete_ion_assessment(), delete_ion_experience(), get_company_ion_skills_summary(), get_engineer_current_skills(), get_engineer_skills_history(), get_single_ion_experience(), list_ion_experiences() (+2 more)

### Community 31 - "test_phase5fb_transfer_backend.py"
Cohesion: 0.12
Nodes (10): _CreateDb, _fixture(), _Scalar, test_request_creation_leaves_primary_site_unchanged(), test_request_creation_rejects_duplicate_pending(), test_self_approval_is_rejected(), execute(), test_stale_source_site_is_rejected_before_approval() (+2 more)

### Community 32 - "test_staging_database_guard.py"
Cohesion: 0.07
Nodes (35): verify_local_staging_database(), fix_date_order(), swap_month_day(), EngineerMatchItem, EngineerMatchRequest, EngineerMatchResponse, evaluate_engineer_match(), match_engineers() (+27 more)

### Community 33 - "alembic_fresh_rds/env.py"
Cohesion: 0.07
Nodes (33): _all_script_revisions(), _catalog_inventory(), _fresh_upgrade_steps(), FreshRdsConfigurationError, FreshRdsTarget, load_target_configuration(), _migration_attributes(), _normalize_attnums() (+25 more)

### Community 34 - "EngineersPage.tsx"
Cohesion: 0.08
Nodes (43): COUNTRY_OPTIONS, FAMILIES_BY_PROCESS, FindEngineerMatchDrawer(), FindEngineerMatchDrawerProps, PROCESS_OPTIONS, PRODUCTS_BY_FAMILY, SearchableMultiSelect(), SearchableMultiSelectOption (+35 more)

### Community 36 - "scenes/lib.js"
Cohesion: 0.08
Nodes (49): destroy(), cloudCanvas(), mount(), mount(), mount(), mount(), mount(), mount() (+41 more)

### Community 37 - "photos.mjs"
Cohesion: 0.06
Nodes (69): ALIAS, argv, byId, cmdPath(), craftFits(), craftOf(), CRAFTS, credit() (+61 more)

### Community 38 - "routers/travel.py"
Cohesion: 0.11
Nodes (10): delete_existing_travel(), read_travel_arrangements(), update_existing_travel(), TravelUpdate, create_travel(), delete_travel(), get_engineer_travel(), get_schedule_travel() (+2 more)

### Community 39 - "sites.py"
Cohesion: 0.17
Nodes (19): get_db_health(), get_health(), change_site_access(), create_site_access(), list_eligible_site_access_users(), list_my_sites(), list_site_access(), list_site_capabilities() (+11 more)

### Community 40 - "engineer_site_transfer_requests.py"
Cohesion: 0.36
Nodes (8): approve_transfer_request(), cancel_transfer_request(), create_transfer_request(), get_transfer_request(), list_transfer_requests(), reject_transfer_request(), EngineerSiteTransferRequestCreate, EngineerSiteTransferRequestReview

### Community 41 - "react"
Cohesion: 0.11
Nodes (36): lucide-react, react, ErrorState(), ErrorStateProps, CardSkeleton(), LoadingSkeletonProps, StatCard(), StatCardProps (+28 more)

### Community 42 - "FreshRdsInfrastructureTests"
Cohesion: 0.09
Nodes (3): _CatalogConnection, FreshRdsInfrastructureTests, _load_pure_environment_namespace()

### Community 43 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 44 - "io"
Cohesion: 0.15
Nodes (18): create_test_excel_bytes(), create_test_excel_bytes(), get_auth_token(), test_upload_photo_cross_company_rejection(), test_upload_photo_invalid_file_format(), test_upload_photo_oversized_file(), test_upload_photo_sharepoint_failure_rolls_back(), test_upload_photo_success_updates_db_and_audit() (+10 more)

### Community 46 - "test_f0_migration.py"
Cohesion: 0.32
Nodes (5): _calls(), _columns(), F0MigrationTests, _literal(), _tree()

### Community 47 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 48 - "export_engineer_credentials"
Cohesion: 0.15
Nodes (7): check_main_admin(), create_user(), export_engineer_credentials(), get_admin_overview(), get_audit_logs(), list_users(), update_user()

### Community 50 - "ion_skill_service.py"
Cohesion: 0.23
Nodes (12): IonEngineerCurrentSkillItem, IonEngineerSkillSummaryResponse, IonSkillAssessmentCreateItem, IonSkillAssessmentResponse, IonSkillAssessmentUpdateItem, IonSkillExperienceCreate, IonSkillExperienceResponse, IonSkillExperienceUpdate (+4 more)

### Community 51 - "App.tsx"
Cohesion: 0.05
Nodes (81): framer-motion, react-router-dom, App(), queryClient, EmptyState(), EmptyStateProps, ErrorBoundary, Props (+73 more)

### Community 53 - "clamp"
Cohesion: 0.19
Nodes (20): clamp(), cssHex(), filmicInv(), filmicJs(), fromOklab(), gam22(), groundPalette(), hexRgb() (+12 more)

### Community 56 - "test_fresh_rds_schema_migrations.py"
Cohesion: 0.33
Nodes (5): _calls(), _columns_and_fks(), _files_by_tree(), FreshRdsSchemaMigrationTests, _literal()

### Community 58 - ".oxlintrc.json"
Cohesion: 0.33
Nodes (5): plugins, rules, react/only-export-components, react/rules-of-hooks, $schema

### Community 61 - "engineer_site_transfer_service.py"
Cohesion: 0.28
Nodes (18): EngineerSiteTransferRequest, EngineerSiteTransferRequestResponse, approve_transfer_request(), cancel_transfer_request(), create_transfer_request(), get_transfer_request(), _in_scope(), _is_vishay() (+10 more)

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

### Community 71 - "index.ts"
Cohesion: 0.07
Nodes (48): AddPerformanceModalProps, DeploymentDiarySection(), DeploymentDiarySectionProps, useCreateDeploymentDiary(), useDeleteDeploymentDiary(), useDeploymentDiaries(), useUpdateDeploymentDiary(), useReviewTierProgression() (+40 more)

### Community 72 - "dotted-globe/effect.js"
Cohesion: 0.08
Nodes (55): CITIES, earthSampler(), easeInOut(), easeOut(), fib(), hueIn(), LAKES, LAND (+47 more)

### Community 73 - "build.js"
Cohesion: 0.08
Nodes (50): add(), AXES, axisAngle(), axisOf(), build(), BUILTIN, checkSpec(), colorOf() (+42 more)

### Community 74 - "get_company_operational_alerts"
Cohesion: 0.17
Nodes (6): read_company_operational_alerts(), read_engineer_operational_alerts(), read_schedule_operational_alerts(), get_company_operational_alerts(), get_engineer_operational_alerts(), get_schedule_operational_alerts()

### Community 75 - "AST"
Cohesion: 0.15
Nodes (8): _all_field_foreign_keys(), B4B07SourceConsistencyTests, _field_foreign_keys(), _foreign_keys(), _read(), EngineerLevelAlignmentTests, _migration_level_length(), _string_length()

### Community 80 - "test_f0_2_env_compatibility.py"
Cohesion: 0.21
Nodes (3): FreshRdsEnvironmentCompatibilityTests, execute(), _without_execution_entrypoint()

### Community 82 - "_Rows"
Cohesion: 0.12
Nodes (3): _IdentityConnection, _Rows, _sha256()

### Community 85 - "engineer_service.py"
Cohesion: 0.10
Nodes (20): ScheduleCreate, apply_vishay_engineer_site_scope(), create_engineer(), delete_engineer(), _engineer_deletion_blockers(), get_engineer_by_id(), get_engineer_filter_options(), get_engineer_report_data() (+12 more)

### Community 86 - "get_accessible_site_ids"
Cohesion: 0.23
Nodes (7): get_accessible_site_ids(), _FakeDb, _ScalarResult, test_client_and_viewer_are_read_only_company_wide_for_vishay(), test_explicit_access_requires_active_write_row_for_write_scope(), test_manager_gets_all_active_vishay_sites_without_site_rows(), _user()

### Community 87 - "start.mjs"
Cohesion: 0.05
Nodes (45): ALIAS, allTypes, args, axisOrder(), axisVal(), block(), buttonInk(), dealTypes() (+37 more)

### Community 95 - "fx.js"
Cohesion: 0.07
Nodes (45): BASE_UNIFORMS, CALM_SPOTS, clamp(), compose(), cssToHex(), DEFAULT_PALETTE, enforceBudget(), FOCAL (+37 more)

### Community 96 - "copy-lint.mjs"
Cohesion: 0.07
Nodes (47): APART, args, attrOf(), BLOCK, brandsOf(), CAST, CAST_CO, clip() (+39 more)

### Community 98 - "test_vishay_engineer_directory.py"
Cohesion: 0.21
Nodes (5): _CapturingDb, _EmptyResult, _query(), test_company_wide_vishay_directory_includes_unassigned_engineers(), test_site_scoped_vishay_directory_does_not_expand_to_unassigned_engineers()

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
Cohesion: 0.16
Nodes (5): create_new_deployment_diary(), delete_existing_deployment_diary(), read_deployment_diaries(), read_single_deployment_diary(), update_existing_deployment_diary()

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
Cohesion: 0.07
Nodes (47): clashes(), dealable(), filterEffects(), fitsKind(), kindOf(), KINDS, parseSlot(), pick() (+39 more)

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
Cohesion: 0.05
Nodes (33): args, child, chrome, defaultProfile(), guard, here, { heroes }, kill() (+25 more)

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

### Community 141 - "site_access_service.py"
Cohesion: 0.18
Nodes (11): get_dashboard(), get_user_authorized_company_ids(), is_client(), is_fab_manager(), is_ops_executive(), is_viewer(), _authorized_admin_for_site(), grant_site_access() (+3 more)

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
Cohesion: 0.15
Nodes (11): DeploymentDiary, DeploymentDiaryCreate, DeploymentDiaryResponse, DeploymentDiaryUpdate, create_deployment_diary(), delete_deployment_diary(), enrich_diary_metadata(), get_active_schedules_for_engineer() (+3 more)

### Community 146 - "pathlib"
Cohesion: 0.14
Nodes (5): read(), test_admin_restrictions_remain_explicit(), test_engineer_and_schedule_record_guards_cover_remaining_detail_mutations(), test_remaining_list_and_aggregate_layers_use_site_scope(), test_sensitive_router_paths_resolve_authoritative_scope_or_write_guard()

### Community 147 - "deal.mjs"
Cohesion: 0.15
Nodes (16): args, darkIds(), dealOnce(), draw(), fits(), HAS, here, hero (+8 more)

### Community 148 - "validate_vishay_upload_rows"
Cohesion: 0.15
Nodes (14): download_report(), register_report_ownership(), _report_metadata_path(), validate_vishay_upload_rows(), FakeDb, report_setup(), test_authorized_report_download_and_owner_enforcement(), test_cross_company_and_invalid_schedule_references_are_rejected() (+6 more)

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

### Community 158 - "layout.js"
Cohesion: 0.37
Nodes (12): collage(), film(), init(), letters(), liveWord(), lockLines(), other(), phone() (+4 more)

### Community 159 - "test_phase5e_site_access.py"
Cohesion: 0.12
Nodes (10): list_site_access(), revoke_site_access(), _site_access_scope(), test_client_and_viewer_cannot_inspect_assignments(), test_delete_site_access_removes_assignment(), test_eligible_user_query_requires_active_vishay_association(), test_listing_is_server_scoped_and_returns_assignment_details(), test_site_access_scope_allows_manager_and_explicit_operations_roles() (+2 more)

### Community 160 - "block"
Cohesion: 0.21
Nodes (14): allow(), applyWaivers(), block(), errorReason(), guard, killTree(), readJson(), readLedger() (+6 more)

### Community 161 - "product-turntable/object.js"
Cohesion: 0.21
Nodes (11): CAM, cross(), dot(), fitCamera(), FORMS, LABELS, NAMES, norm() (+3 more)

### Community 162 - "get_authorized_vishay_site_ids"
Cohesion: 0.37
Nodes (8): check_not_engineer(), export_report_csv(), read_category_report(), read_deployments_by_country_report(), read_escalations_report(), read_feedback_report(), read_reports_summary(), get_authorized_vishay_site_ids()

### Community 163 - "UUID"
Cohesion: 0.11
Nodes (19): Base, run_migration(), run_migrations(), CompanySettings, CompanySite, FabWaferCapability, Leave, MissedSchedule (+11 more)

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

### Community 172 - "get_tier_progression_tasks"
Cohesion: 0.13
Nodes (8): get_tier_progression_tasks(), review_tier_progression_task(), evaluate_engineer_tier_progression(), generate_tier_progression_tasks(), get_next_tier(), get_tier_progression_tasks(), normalize_tier_string(), process_tier_review_task()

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

### Community 184 - "UUID"
Cohesion: 0.08
Nodes (34): Company, Engineer, User, refresh(), test_engineer_deletion_requests_flow(), create_access_token(), get_password_hash(), run_all_upload_tests() (+26 more)

### Community 185 - "get_weekly_review_summary"
Cohesion: 0.18
Nodes (6): ReviewTaskResponse, MissingFeedbackItem, OverdueActionItem, WeeklyReviewKPIs, WeeklyReviewResponse, get_weekly_review_summary()

### Community 187 - "skills.py"
Cohesion: 0.11
Nodes (12): create_engineer_skill(), delete_existing_skill(), read_skills(), update_existing_skill(), SkillCreate, SkillResponse, SkillUpdate, create_skill() (+4 more)

### Community 188 - "useSkills.ts"
Cohesion: 0.30
Nodes (13): useCreateSkill(), useDeleteSkill(), useEngineerSkills(), useSkillDetail(), useUpdateSkill(), createSkill(), deleteSkill(), getEngineerSkills() (+5 more)

### Community 190 - "test_vishay_schedule_workflow.py"
Cohesion: 0.22
Nodes (3): _CapturingDb, _EmptyRows, test_schedule_listing_applies_site_filter_before_pagination()

### Community 191 - "runSweep"
Cohesion: 0.67
Nodes (4): bySev(), clean(), lostFindings(), runSweep()

### Community 212 - "shaderLint"
Cohesion: 0.50
Nodes (4): glslIn(), isGLSL(), lintGLSL(), shaderLint()

### Community 213 - "scripts"
Cohesion: 0.50
Nodes (4): scripts, build, dev, preview

### Community 214 - "AuthContext.tsx"
Cohesion: 0.18
Nodes (12): ClientHeaderProps, AuthContext, AuthContextType, AuthProvider(), UserContext, UserContextType, getCurrentUser(), login() (+4 more)

### Community 215 - "check_startup_side_effects.py"
Cohesion: 0.31
Nodes (4): main(), _module_level_nodes(), visit(), _terminal_name()

### Community 217 - "get_vishay_company_ids"
Cohesion: 0.30
Nodes (11): get_vishay_company_ids(), apply_comp_filter(), apply_site_filter(), export_report_csv(), get_category_report(), get_deployments_by_country_report(), get_escalations_report(), get_feedback_report() (+3 more)

### Community 220 - "get_dashboard_metrics"
Cohesion: 0.31
Nodes (8): ActionChecklistItem, CountryDistributionItem, DashboardMetricsResponse, DeploymentTrendMonth, KPIStats, RecentActivityItem, StatusDistributionItem, get_dashboard_metrics()

### Community 221 - "delete_existing_performance"
Cohesion: 0.24
Nodes (4): create_new_performance(), delete_existing_performance(), read_performances(), update_existing_performance()

### Community 224 - "useLeaves.ts"
Cohesion: 0.40
Nodes (9): useLeaveDetail(), createLeaveRecord(), deleteLeaveRecord(), getEngineerLeaves(), getLeaveById(), getLeaves(), mapApiLeaveToFrontend(), updateLeaveRecord() (+1 more)

### Community 231 - "alembic/env.py"
Cohesion: 0.47
Nodes (3): get_safe_database_url(), run_migrations_offline(), run_migrations_online()

### Community 234 - "schemas/reports.py"
Cohesion: 0.60
Nodes (3): CategoryReportResponse, DistributionMetric, ReportsSummaryResponse

## Knowledge Gaps
- **1 isolated node(s):** `{ color, normalizePalette, readPalette, GLSL_LIB }`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1488 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **89 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `lib()` connect `lib` to `consistency.mjs`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Are the 113 inferred relationships involving `User` (e.g. with `migrate_multitenant()` and `check_main_admin()`) actually correct?**
  _`User` has 113 INFERRED edges - model-reasoned connections that need verification._
- **What connects `{ color, normalizePalette, readPalette, GLSL_LIB }` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `EngineerProfilePage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.11006128702757917 - nodes in this community are weakly interconnected._
- **Why does `User` connect `UUID` to `Session`, `delete_request_service.py`, `client_service.py`, `typing`, `upload.py`, `site_access_service.py`, `company_theme_service.py`, `IonSkillAssessment`, `schedules.py`, `log_audit`, `settings.py`, `engineer_status_change_request_service.py`, `get_current_engineer_profile`, `is_engineer_user`, `test_staging_database_guard.py`, `get_authorized_vishay_site_ids`, `UUID`, `sites.py`, `engineer_site_transfer_requests.py`, `io`, `export_engineer_credentials`, `TestPaginationAndPerformance`, `ion_skill_service.py`, `engineer_site_transfer_service.py`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Are the 49 inferred relationships involving `Engineer` (e.g. with `request_engineer_deletion()` and `generate_engineer_report_summary()`) actually correct?**
  _`Engineer` has 49 INFERRED edges - model-reasoned connections that need verification._
- **Should `Session` be split into smaller, more focused modules?**
  _Cohesion score 0.08166969147005444 - nodes in this community are weakly interconnected._