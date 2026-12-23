# Graph Report - GFO  (2026-12-23)

## Corpus Check
- 655 files · ~1,409,614 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 101 file(s) not represented in the graph (top: .css 86, (none) 5, .example 3)

## Summary
- 5264 nodes · 16566 edges · 253 communities (153 shown, 100 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 750 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ce53f07b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- EngineerProfilePage.tsx
- schedules.py
- User
- package.json
- EngineerIonSkillMatrixTab.tsx
- export_engineer_credentials
- travel_service.py
- test_f0_4c_silent_noop.py
- useSchedule.ts
- client_service.py
- list_engineer_deletion_requests
- bulk_upload
- f0_core_fresh_schema.py
- CompanyContext.tsx
- settings.py
- enforce_company_isolation
- useAuth
- get_tier_progression_tasks
- lib
- engineer_status_change_request_service.py
- get_vishay_company_ids
- object_to_dict
- SiteAccessPage.tsx
- sites.py
- visa_service.py
- User
- shared.js
- diagram.js
- deal.mjs
- inspect_db_metadata.py
- test_phase5e_site_access.py
- services/engineer_matching.py
- test_staging_database_guard.py
- alembic_fresh_rds/env.py
- EngineersPage_20261216161456.tsx
- clamp
- scenes/lib.js
- photos.mjs
- is_main_admin
- test_phase5g2_upload_security.py
- ClientPortalPage.tsx
- Session
- FreshRdsInfrastructureTests
- compilerOptions
- make-posters.mjs
- test_f0_migration.py
- compilerOptions
- index.ts
- TestPaginationAndPerformance
- _CreateDb
- react
- useSkills.ts
- SharePointServiceError
- test_fresh_rds_schema_migrations.py
- .oxlintrc.json
- Settings
- log_audit
- tsconfig.json
- vercel.json
- consistency.mjs
- pathlib
- shader
- icons.mjs
- bulk_upload_service.py
- dotted-globe/effect.js
- build.js
- pick.js
- AST
- die
- test_f0_2_env_compatibility.py
- _Rows
- unittest
- delete_existing_performance
- useCompany
- start.mjs
- test_vishay_schedule_workflow.py
- fx.js
- copy-lint.mjs
- update_company_theme
- staticChecks
- photo.js
- gate.mjs
- bake.mjs
- ref_node_fs
- moments.mjs
- User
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
- test_phase5c_site_authorization.py
- soft-light-bars/effect.js
- photoGL
- sleep
- create_deployment_diary
- test_phase5g1_remaining_site_isolation.py
- resolve_effective_company_id
- EngineerCreate
- pathlib
- product-render/auto.js
- withLoop
- EngineersPage.tsx
- stage
- mountProduct
- bakeDraw
- line-engraving/effect.js
- test_senior_engineer_feature
- layout.js
- create_performance
- block
- product-turntable/object.js
- typing
- halftone-screen/effect.js
- ruled-grounds/effect.js
- init
- gradient-mesh/effect.js
- s
- painterly-landscape/effect.js
- list_delete_requests
- film-light-leak/effect.js
- god-rays/effect.js
- prism-dispersion/effect.js
- _scenes/auto.js
- test_vishay_engineer_directory.py
- aurora-curtains/effect.js
- silk-folds/effect.js
- print-globe/object.js
- browserChecks
- _print-core/auto.js
- list_engineer_status_change_requests
- picture-develops/moment.js
- delete_existing_missed_schedule
- schemas/schedule.py
- photo-chapters/moment.js
- chat/fragment.js
- word-highlight/moment.js
- { color, normalizePalette, readPalette, GLSL_LIB }
- delete_existing_skill
- alembic/env.py
- fix_date_order
- routers/reports.py
- test_vishay_assigned_fab.py
- refsOf
- schemas/weekly_review.py
- test_f5_1_engineer_level_alignment.py
- delete_existing_missed_schedule
- dotOf
- UUID
- 0001_add_engineer_account_fields.py
- delete_request_service.py
- f1_tenant_settings.py
- shaderLint
- f2_operational.py
- f3_audit_requests.py
- f4_ion_upload.py
- f6_engineer_site_transfer.py
- read_root

## God Nodes (most connected - your core abstractions)
1. `User` - 219 edges
2. `Engineer` - 154 edges
3. `lib()` - 148 edges
4. `Company` - 126 edges
5. `enforce_company_isolation()` - 99 edges
6. `react` - 96 edges
7. `useCompany()` - 94 edges
8. `useAuth()` - 86 edges
9. `Schedule` - 83 edges
10. `lucide-react` - 78 edges

## Surprising Connections (you probably didn't know these)
- `test_deployment_diary_flow()` --uses--> `Company`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/company.py
- `test_deployment_diary_flow()` --uses--> `Engineer`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/engineer.py
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryCreate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryUpdate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py
- `test_company_theme_api()` --uses--> `User`  [INFERRED]
  scratch/test_company_theme.py → backend/app/models/user.py

## Import Cycles
- 2-file cycle: `src/context/CompanyContext.tsx -> src/services/company.ts -> src/context/CompanyContext.tsx`

## Communities (253 total, 100 thin omitted)

### Community 0 - "EngineerProfilePage.tsx"
Cohesion: 0.11
Nodes (69): AddPerformanceModal(), EngineerPhotoUploadModal(), GlobalSearch(), GlobalSearchProps, TableSkeleton(), Column, Table(), TableProps (+61 more)

### Community 1 - "schedules.py"
Cohesion: 0.12
Nodes (15): create_schedule_missed_schedule(), create_schedule_performance(), create_schedule_travel(), delete_existing_schedule(), mark_schedule_comment_addressed(), read_schedule_missed_schedules(), read_schedule_performance(), read_schedule_readiness() (+7 more)

### Community 2 - "User"
Cohesion: 0.04
Nodes (49): migrate_multitenant(), UserCompany, get_accessible_companies(), get_me(), login(), logout(), check_global_admin(), create_new_user() (+41 more)

### Community 3 - "package.json"
Cohesion: 0.09
Nodes (29): allowScripts, esbuild@0.25.12, devDependencies, autoprefixer@^10.4.20, postcss@^8.5.3, tailwindcss@^3.4.17, @types/node@^22.13.10, @types/react@^18.3.18 (+21 more)

### Community 4 - "EngineerIonSkillMatrixTab.tsx"
Cohesion: 0.09
Nodes (59): react-dom, DeleteRequestModal(), DeleteRequestModalProps, EngineerIonSkillMatrixTab(), EngineerIonSkillMatrixTabProps, formatDateShort(), AssessmentDraft, IonAddEditExperienceModal() (+51 more)

### Community 5 - "export_engineer_credentials"
Cohesion: 0.15
Nodes (7): check_main_admin(), create_user(), export_engineer_credentials(), get_admin_overview(), get_audit_logs(), list_users(), update_user()

### Community 6 - "travel_service.py"
Cohesion: 0.13
Nodes (8): delete_existing_travel(), read_travel_arrangements(), update_existing_travel(), delete_travel(), get_engineer_travel(), get_schedule_travel(), get_travel_paginated(), update_travel()

### Community 7 - "test_f0_4c_silent_noop.py"
Cohesion: 0.16
Nodes (4): _Connection, FreshRdsSilentNoopTests, _load_pure_environment_namespace(), _Rows

### Community 8 - "useSchedule.ts"
Cohesion: 0.07
Nodes (63): useLeaveDetail(), usePerformanceDetail(), useMarkScheduleCommentAddressed(), useSchedules, useUpdateScheduleCommentStatus(), useTravelDetail(), useExpiringVisas(), useProgressiveVisa() (+55 more)

### Community 9 - "client_service.py"
Cohesion: 0.08
Nodes (41): get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_expertise(), get_client_geography(), get_client_overview(), get_client_workforce(), ClientAuthorizedCompany (+33 more)

### Community 10 - "list_engineer_deletion_requests"
Cohesion: 0.27
Nodes (3): approve_deletion_request(), list_engineer_deletion_requests(), reject_deletion_request()

### Community 11 - "bulk_upload"
Cohesion: 0.13
Nodes (15): bulk_upload(), clean_val(), map_engineer_header(), norm_date(), norm_str(), norm_uuid(), normalize_header(), parse_boolean() (+7 more)

### Community 13 - "CompanyContext.tsx"
Cohesion: 0.06
Nodes (61): axios@^1.8.2, axios, EngineerIndividualReportViewProps, CompanyThemeSection(), CompanyThemeSectionProps, applyEngineerTheme(), applyThemePreset(), AXCELIS_CCS_THEME (+53 more)

### Community 14 - "settings.py"
Cohesion: 0.10
Nodes (16): CompanyThemeSettings, create_company_endpoint(), delete_company_endpoint(), read_companies(), update_company_endpoint(), CompanyCreate, CompanyResponse, CompanyUpdate (+8 more)

### Community 15 - "enforce_company_isolation"
Cohesion: 0.07
Nodes (11): create_new_deployment_diary(), delete_existing_deployment_diary(), read_deployment_diaries(), read_single_deployment_diary(), update_existing_deployment_diary(), read_derived_pto(), download_report(), get_upload_detail() (+3 more)

### Community 16 - "useAuth"
Cohesion: 0.05
Nodes (83): dependencies, clsx@^2.1.1, framer-motion@^12.4.10, lucide-react@^0.479.0, react@^18.3.1, react-dom@^18.3.1, react-router-dom@^7.3.0, tailwind-merge@^3.0.2 (+75 more)

### Community 17 - "get_tier_progression_tasks"
Cohesion: 0.08
Nodes (13): get_tier_progression_tasks(), review_tier_progression_task(), ReviewTaskBase, ReviewTaskCreate, ReviewTaskResponse, ReviewTaskReview, evaluate_engineer_tier_progression(), generate_tier_progression_tasks() (+5 more)

### Community 18 - "lib"
Cohesion: 0.06
Nodes (135): lib(), add(), arrive(), audit(), backdrop(), barRoot(), beneath(), bordered() (+127 more)

### Community 19 - "engineer_status_change_request_service.py"
Cohesion: 0.19
Nodes (13): EngineerStatusChangeRequest, request_engineer_status_change(), EngineerStatusChangeRequestCreate, EngineerStatusChangeRequestResponse, EngineerStatusChangeRequestReview, get_engineer_filter_options(), get_engineers_paginated(), _years_only_numeric_expression() (+5 more)

### Community 20 - "get_vishay_company_ids"
Cohesion: 0.08
Nodes (17): delete_existing_leave(), read_leaves(), update_existing_leave(), delete_existing_visa(), read_visas(), update_existing_visa(), update_visa_comment_status(), LeaveCreate (+9 more)

### Community 21 - "object_to_dict"
Cohesion: 0.07
Nodes (34): create_ion_experience(), delete_ion_assessment(), delete_ion_experience(), get_company_ion_skills_summary(), get_engineer_current_skills(), get_engineer_skills_history(), get_single_ion_experience(), list_ion_experiences() (+26 more)

### Community 22 - "SiteAccessPage.tsx"
Cohesion: 0.22
Nodes (15): SearchableMultiSelect(), SearchableMultiSelectOption, SearchableMultiSelectProps, ADMIN_ROLES, responseStatus(), SiteAccessPage(), EligibleSiteAccessUser, getEligibleSiteAccessUsers() (+7 more)

### Community 23 - "sites.py"
Cohesion: 0.14
Nodes (20): get_db_health(), get_health(), change_site_access(), create_site_access(), list_eligible_site_access_users(), list_my_sites(), list_site_access(), list_site_capabilities() (+12 more)

### Community 24 - "visa_service.py"
Cohesion: 0.15
Nodes (14): generate_engineer_report_summary(), UserOwnerSummary, VisaCommentStatusUpdate, VisaCommentUpdate, VisaCreate, VisaResponse, VisaUpdate, create_visa() (+6 more)

### Community 25 - "User"
Cohesion: 0.05
Nodes (26): VishaySkillMatrix, ContactUpdatePayload, create_my_pto_request(), create_my_skill(), delete_my_skill(), get_current_engineer_profile(), get_my_current_schedule(), get_my_leaves() (+18 more)

### Community 26 - "shared.js"
Cohesion: 0.06
Nodes (93): init(), PARAMS, init(), PARAMS, DATA, FULL, init(), MONTHS (+85 more)

### Community 27 - "diagram.js"
Cohesion: 0.05
Nodes (46): api, auto(), axesOf(), CAPS, clamp(), cleanName(), Diagram, ease() (+38 more)

### Community 28 - "deal.mjs"
Cohesion: 0.15
Nodes (16): args, darkIds(), dealOnce(), draw(), fits(), HAS, here, hero (+8 more)

### Community 29 - "inspect_db_metadata.py"
Cohesion: 0.05
Nodes (49): main(), _module_level_nodes(), visit(), _terminal_name(), _approved_query(), _collect_aggregates(), _collect_alembic_version(), _collect_constraints() (+41 more)

### Community 30 - "test_phase5e_site_access.py"
Cohesion: 0.13
Nodes (8): test_client_and_viewer_cannot_inspect_assignments(), test_delete_site_access_removes_assignment(), delete(), test_eligible_user_query_requires_active_vishay_association(), test_listing_is_server_scoped_and_returns_assignment_details(), test_site_access_scope_allows_manager_and_explicit_operations_roles(), test_site_access_scope_rejects_site_outside_authorized_scope(), user()

### Community 31 - "services/engineer_matching.py"
Cohesion: 0.15
Nodes (14): EngineerMatchItem, EngineerMatchRequest, EngineerMatchResponse, evaluate_engineer_match(), match_engineers(), normalize_country(), resolve_taxonomy(), test_match_engineers_service_tenant_isolation_and_overlap() (+6 more)

### Community 32 - "test_staging_database_guard.py"
Cohesion: 0.27
Nodes (15): verify_local_staging_database(), create_mock_session(), test_batch_provision_service_rejects_supabase_unconditionally(), test_export_endpoint_rejects_supabase_database_via_client(), test_guard_allows_valid_local_staging_ipv6(), test_guard_allows_valid_local_staging_localhost(), test_guard_allows_valid_local_staging_socket(), test_guard_rejects_arbitrary_remote_host() (+7 more)

### Community 33 - "alembic_fresh_rds/env.py"
Cohesion: 0.07
Nodes (33): _all_script_revisions(), _catalog_inventory(), _fresh_upgrade_steps(), FreshRdsConfigurationError, FreshRdsTarget, load_target_configuration(), _migration_attributes(), _normalize_attnums() (+25 more)

### Community 34 - "EngineersPage_20261216161456.tsx"
Cohesion: 0.13
Nodes (9): COMPETENCY_LEVEL_OPTIONS, MODULE_TYPE_OPTIONS, VISHAY_MODULE_OPTIONS, COMPETENCY_LEVEL_OPTIONS, MODULE_TYPE_OPTIONS, VISHAY_MODULE_OPTIONS, COMPETENCY_LEVEL_OPTIONS, MODULE_TYPE_OPTIONS (+1 more)

### Community 35 - "clamp"
Cohesion: 0.19
Nodes (20): clamp(), cssHex(), filmicInv(), filmicJs(), fromOklab(), gam22(), groundPalette(), hexRgb() (+12 more)

### Community 36 - "scenes/lib.js"
Cohesion: 0.08
Nodes (49): destroy(), cloudCanvas(), mount(), mount(), mount(), mount(), mount(), mount() (+41 more)

### Community 37 - "photos.mjs"
Cohesion: 0.06
Nodes (69): ALIAS, argv, byId, cmdPath(), craftFits(), craftOf(), CRAFTS, credit() (+61 more)

### Community 38 - "is_main_admin"
Cohesion: 0.10
Nodes (39): get_company_theme(), get_dashboard(), match_engineers_endpoint(), require_manager_or_admin(), get_current_user_profile(), update_current_user_profile(), enforce_delete_permission(), enforce_record_site_access() (+31 more)

### Community 39 - "test_phase5g2_upload_security.py"
Cohesion: 0.18
Nodes (12): _report_metadata_path(), validate_vishay_upload_rows(), FakeDb, report_setup(), test_authorized_report_download_and_owner_enforcement(), test_cross_company_and_invalid_schedule_references_are_rejected(), test_inactive_site_reference_is_rejected(), test_report_site_scope_tampering_and_expiry_are_rejected() (+4 more)

### Community 40 - "ClientPortalPage.tsx"
Cohesion: 0.05
Nodes (66): ClientCompanyDetailModal(), ClientCompanyDetailModalProps, ClientCompanyShowcase(), ClientCompanyShowcaseProps, ClientDeploymentSection(), ClientDeploymentSectionProps, ClientExpertiseSection(), ClientExpertiseSectionProps (+58 more)

### Community 41 - "Session"
Cohesion: 0.11
Nodes (26): complete_engineer_training(), create_engineer(), create_engineer_leave(), create_engineer_schedule(), create_engineer_skill(), create_engineer_visa(), delete_existing_engineer(), get_engineer_photo() (+18 more)

### Community 42 - "FreshRdsInfrastructureTests"
Cohesion: 0.09
Nodes (3): _CatalogConnection, FreshRdsInfrastructureTests, _load_pure_environment_namespace()

### Community 43 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 44 - "make-posters.mjs"
Cohesion: 0.11
Nodes (14): args, child, guard, here, kill(), MIME, opt(), portFile (+6 more)

### Community 46 - "test_f0_migration.py"
Cohesion: 0.32
Nodes (5): _calls(), _columns(), F0MigrationTests, _literal(), _tree()

### Community 47 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 48 - "index.ts"
Cohesion: 0.06
Nodes (45): useDeleteDeploymentDiary(), useUpdateDeploymentDiary(), useReviewTierProgression(), useTierProgressionTasks(), useWeeklyReview(), WeeklyReviewPage(), createDeploymentDiary(), deleteDeploymentDiary() (+37 more)

### Community 50 - "_CreateDb"
Cohesion: 0.12
Nodes (10): _CreateDb, _fixture(), _Scalar, test_request_creation_leaves_primary_site_unchanged(), test_request_creation_rejects_duplicate_pending(), test_self_approval_is_rejected(), execute(), test_stale_source_site_is_rejected_before_approval() (+2 more)

### Community 51 - "react"
Cohesion: 0.07
Nodes (51): App(), queryClient, ClientHeaderProps, ErrorBoundary, NotificationToastContainer(), AdminRoute(), ClientRoute(), EngineerRoute() (+43 more)

### Community 53 - "useSkills.ts"
Cohesion: 0.26
Nodes (14): useCreateSkill(), useDeleteSkill(), useEngineerSkills(), useSkillDetail(), useSkills(), useUpdateSkill(), createSkill(), deleteSkill() (+6 more)

### Community 56 - "test_fresh_rds_schema_migrations.py"
Cohesion: 0.33
Nodes (5): _calls(), _columns_and_fks(), _files_by_tree(), FreshRdsSchemaMigrationTests, _literal()

### Community 58 - ".oxlintrc.json"
Cohesion: 0.33
Nodes (5): plugins, rules, react/only-export-components, react/rules-of-hooks, $schema

### Community 61 - "log_audit"
Cohesion: 0.15
Nodes (29): EngineerSiteTransferRequest, approve_transfer_request(), cancel_transfer_request(), create_transfer_request(), get_transfer_request(), list_transfer_requests(), reject_transfer_request(), EngineerSiteTransferRequestCreate (+21 more)

### Community 67 - "consistency.mjs"
Cohesion: 0.03
Nodes (58): argv, asJson, AUDIENCE, BANNED, BUSY_EDGE, BUSY_RNG, CATEGORY, CHECKS (+50 more)

### Community 68 - "pathlib"
Cohesion: 0.31
Nodes (3): B4B073DeletionWorkflowTests, _function_source(), _read()

### Community 69 - "shader"
Cohesion: 0.06
Nodes (56): mount(), params, tones(), uniforms(), mount(), params, tones(), uniforms() (+48 more)

### Community 70 - "icons.mjs"
Cohesion: 0.08
Nodes (54): ALIAS, argv, CACHE, checkCmd(), clean(), colours(), contentBox(), fetchCached() (+46 more)

### Community 71 - "bulk_upload_service.py"
Cohesion: 0.48
Nodes (5): create_bulk_upload(), get_bulk_upload_by_id(), get_bulk_uploads_history(), get_bulk_uploads_history_paginated(), update_bulk_upload()

### Community 72 - "dotted-globe/effect.js"
Cohesion: 0.08
Nodes (55): CITIES, earthSampler(), easeInOut(), easeOut(), fib(), hueIn(), LAKES, LAND (+47 more)

### Community 73 - "build.js"
Cohesion: 0.08
Nodes (50): add(), AXES, axisAngle(), axisOf(), build(), BUILTIN, checkSpec(), colorOf() (+42 more)

### Community 74 - "pick.js"
Cohesion: 0.28
Nodes (12): clashes(), dealable(), filterEffects(), fitsKind(), kindOf(), KINDS, parseSlot(), pick() (+4 more)

### Community 75 - "AST"
Cohesion: 0.25
Nodes (5): _all_field_foreign_keys(), B4B07SourceConsistencyTests, _field_foreign_keys(), _foreign_keys(), _read()

### Community 78 - "die"
Cohesion: 0.27
Nodes (9): CDP, die(), findChrome(), inProject(), launch(), perf(), serve(), shot() (+1 more)

### Community 80 - "test_f0_2_env_compatibility.py"
Cohesion: 0.21
Nodes (3): FreshRdsEnvironmentCompatibilityTests, execute(), _without_execution_entrypoint()

### Community 82 - "_Rows"
Cohesion: 0.12
Nodes (3): _IdentityConnection, _Rows, _sha256()

### Community 85 - "delete_existing_performance"
Cohesion: 0.24
Nodes (4): create_new_performance(), delete_existing_performance(), read_performances(), update_existing_performance()

### Community 86 - "useCompany"
Cohesion: 0.06
Nodes (55): recharts@^2.15.1, recharts, @tanstack/react-query, StatCard(), StatCardProps, FileUpload(), HeaderProps, ScheduleCommentsCard() (+47 more)

### Community 87 - "start.mjs"
Cohesion: 0.05
Nodes (45): ALIAS, allTypes, args, axisOrder(), axisVal(), block(), buttonInk(), dealTypes() (+37 more)

### Community 89 - "test_vishay_schedule_workflow.py"
Cohesion: 0.21
Nodes (4): get_schedules_paginated(), _CapturingDb, _EmptyRows, test_schedule_listing_applies_site_filter_before_pagination()

### Community 95 - "fx.js"
Cohesion: 0.07
Nodes (45): BASE_UNIFORMS, CALM_SPOTS, clamp(), compose(), cssToHex(), DEFAULT_PALETTE, enforceBudget(), FOCAL (+37 more)

### Community 96 - "copy-lint.mjs"
Cohesion: 0.07
Nodes (47): APART, args, attrOf(), BLOCK, brandsOf(), CAST, CAST_CO, clip() (+39 more)

### Community 98 - "update_company_theme"
Cohesion: 0.20
Nodes (5): update_company_theme(), CompanyThemeResponse, Config, CompanyThemeUpdate, build_company_theme_response()

### Community 110 - "staticChecks"
Cohesion: 0.20
Nodes (12): applyFlags(), codeOnly(), fileAt(), findPage(), hashOf(), isUrl(), kindArg(), kitIndex() (+4 more)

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

### Community 117 - "User"
Cohesion: 0.07
Nodes (37): Company, Engineer, User, refresh(), test_engineer_deletion_requests_flow(), create_access_token(), decode_access_token(), get_password_hash() (+29 more)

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
Nodes (23): auditFindings(), bySev(), clean(), clusterLooks(), extrasFindings(), groupLike(), groupSame(), invertedLook() (+15 more)

### Community 139 - "motion.js"
Cohesion: 0.19
Nodes (19): boxOf(), counts(), enter(), enterSteps(), fontsIn(), hostOf(), init(), jump() (+11 more)

### Community 140 - "norm"
Cohesion: 0.14
Nodes (19): addressMod, areaMod, basicsMod, CDP, copyChecks(), copyTerms(), holds(), holdsAny() (+11 more)

### Community 141 - "test_phase5c_site_authorization.py"
Cohesion: 0.27
Nodes (6): _FakeDb, _ScalarResult, test_client_and_viewer_are_read_only_company_wide_for_vishay(), test_explicit_access_requires_active_write_row_for_write_scope(), test_manager_gets_all_active_vishay_sites_without_site_rows(), _user()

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

### Community 147 - "resolve_effective_company_id"
Cohesion: 0.09
Nodes (20): run_migration(), CompanySettings, check_settings_admin(), get_company_settings_by_id(), get_current_user_company_settings(), resolve_effective_company_id(), update_settings(), CompanySettingsResponse (+12 more)

### Community 148 - "EngineerCreate"
Cohesion: 0.29
Nodes (4): EngineerCreate, EngineerUpdate, validate_email_val(), validate_phone_val()

### Community 149 - "pathlib"
Cohesion: 0.14
Nodes (3): read(), test_backend_uses_exact_shift_values_and_default(), test_frontend_serializes_and_displays_shift_type()

### Community 150 - "product-render/auto.js"
Cohesion: 0.19
Nodes (15): apply(), ATTRS, cache, claimed, json(), mountAll(), optsOf(), placeOf() (+7 more)

### Community 151 - "withLoop"
Cohesion: 0.20
Nodes (10): init(), init(), DATA, init(), PREV, isStill(), withLoop(), init() (+2 more)

### Community 152 - "EngineersPage.tsx"
Cohesion: 0.10
Nodes (39): COUNTRY_OPTIONS, FAMILIES_BY_PROCESS, FindEngineerMatchDrawer(), FindEngineerMatchDrawerProps, PROCESS_OPTIONS, PRODUCTS_BY_FAMILY, useApproveEngineerDeletionRequest(), useEngineerDeletionRequests() (+31 more)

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

### Community 157 - "test_senior_engineer_feature"
Cohesion: 0.20
Nodes (7): ScheduleUpdate, create_schedule(), delete_schedule(), get_engineer_schedules(), get_schedule_readiness(), update_schedule(), test_senior_engineer_feature()

### Community 158 - "layout.js"
Cohesion: 0.37
Nodes (12): collage(), film(), init(), letters(), liveWord(), lockLines(), other(), phone() (+4 more)

### Community 159 - "create_performance"
Cohesion: 0.21
Nodes (6): create_performance(), delete_performance(), get_engineer_performance(), get_performance_paginated(), get_schedule_performance(), update_performance()

### Community 160 - "block"
Cohesion: 0.23
Nodes (13): allow(), applyWaivers(), block(), errorReason(), guard, killTree(), readJson(), readLedger() (+5 more)

### Community 161 - "product-turntable/object.js"
Cohesion: 0.21
Nodes (11): CAM, cross(), dot(), fitCamera(), FORMS, LABELS, NAMES, norm() (+3 more)

### Community 163 - "typing"
Cohesion: 0.09
Nodes (23): get_db(), global_exception_handler(), DeploymentDiary, UserSiteAccess, DeploymentDiaryCreate, DeploymentDiaryResponse, DeploymentDiaryUpdate, OperationalAlert (+15 more)

### Community 164 - "halftone-screen/effect.js"
Cohesion: 0.38
Nodes (10): clamp(), f1(), fallback(), inks(), layout(), lin(), mount(), params (+2 more)

### Community 165 - "ruled-grounds/effect.js"
Cohesion: 0.38
Nodes (10): clean(), fallback(), geometry(), inBand(), lightAt(), mount(), params, step() (+2 more)

### Community 167 - "init"
Cohesion: 0.18
Nodes (5): init(), init(), done(), init(), POINTER_SVG

### Community 169 - "gradient-mesh/effect.js"
Cohesion: 0.33
Nodes (9): ADD, at(), DEAL, L(), mount(), params, sat(), tones() (+1 more)

### Community 171 - "painterly-landscape/effect.js"
Cohesion: 0.42
Nodes (8): at(), grainLayer(), L(), mount(), params, sat(), tones(), uniforms()

### Community 172 - "list_delete_requests"
Cohesion: 0.27
Nodes (3): approve_delete_request(), list_delete_requests(), reject_delete_request()

### Community 173 - "film-light-leak/effect.js"
Cohesion: 0.50
Nodes (7): guard(), isWarm(), mount(), params, pickEdge(), tones(), uniforms()

### Community 174 - "god-rays/effect.js"
Cohesion: 0.50
Nodes (7): aim(), fits(), mount(), params, tones(), uniforms(), warm()

### Community 175 - "prism-dispersion/effect.js"
Cohesion: 0.50
Nodes (7): hd(), layout(), mount(), params, spectrumCentre(), tones(), uniforms()

### Community 177 - "_scenes/auto.js"
Cohesion: 0.36
Nodes (7): claimed, IDS, json(), LOOPING, mountAll(), scenes, srcOf()

### Community 178 - "test_vishay_engineer_directory.py"
Cohesion: 0.21
Nodes (5): _CapturingDb, _EmptyResult, _query(), test_company_wide_vishay_directory_includes_unassigned_engineers(), test_site_scoped_vishay_directory_does_not_expand_to_unassigned_engineers()

### Community 179 - "aurora-curtains/effect.js"
Cohesion: 0.52
Nodes (6): at(), L(), mount(), params, tones(), uniforms()

### Community 180 - "silk-folds/effect.js"
Cohesion: 0.52
Nodes (6): cool(), mount(), params, sheenTurn(), tones(), uniforms()

### Community 182 - "browserChecks"
Cohesion: 0.20
Nodes (11): browserChecks(), copyChecks(), errLine(), freshProfile(), inProject(), opt(), parseJson(), profileBase() (+3 more)

### Community 183 - "_print-core/auto.js"
Cohesion: 0.47
Nodes (5): claimed, json(), mountAll(), placeOf(), prints

### Community 184 - "list_engineer_status_change_requests"
Cohesion: 0.27
Nodes (3): approve_status_change_request(), list_engineer_status_change_requests(), reject_status_change_request()

### Community 190 - "delete_existing_missed_schedule"
Cohesion: 0.29
Nodes (3): delete_existing_missed_schedule(), read_missed_schedules(), update_existing_missed_schedule()

### Community 191 - "schemas/schedule.py"
Cohesion: 0.22
Nodes (6): AssignedEngineerSummary, ScheduleCommentStatusUpdate, ScheduleCommentUpdate, ScheduleCreate, ScheduleMarkAddressedResponse, ScheduleResponse

### Community 212 - "delete_existing_skill"
Cohesion: 0.29
Nodes (3): delete_existing_skill(), read_skills(), update_existing_skill()

### Community 213 - "alembic/env.py"
Cohesion: 0.38
Nodes (3): get_safe_database_url(), run_migrations_offline(), run_migrations_online()

### Community 215 - "fix_date_order"
Cohesion: 0.36
Nodes (6): fix_date_order(), swap_month_day(), test_both_swapped(), test_end_swapped_start_unswapped(), test_genuinely_invalid_date_order(), test_user_exact_case_start_swapped_end_unswapped()

### Community 217 - "routers/reports.py"
Cohesion: 0.07
Nodes (31): read_company_operational_alerts(), read_engineer_operational_alerts(), read_schedule_operational_alerts(), check_not_engineer(), export_report_csv(), read_category_report(), read_deployments_by_country_report(), read_escalations_report() (+23 more)

### Community 224 - "test_vishay_assigned_fab.py"
Cohesion: 0.48
Nodes (5): read(), test_directory_sends_assigned_fab_and_supports_unassigned_filter(), test_engineer_schema_reuses_primary_site_id(), test_non_vishay_creation_path_remains_conditional(), test_vishay_creation_requires_server_validated_site()

### Community 226 - "refsOf"
Cohesion: 0.22
Nodes (9): attrs(), cssRefs(), jsRefs(), kindOf(), local(), metas(), refsOf(), stripRef() (+1 more)

### Community 232 - "schemas/weekly_review.py"
Cohesion: 0.36
Nodes (4): MissingFeedbackItem, OverdueActionItem, WeeklyReviewKPIs, WeeklyReviewResponse

### Community 233 - "test_f5_1_engineer_level_alignment.py"
Cohesion: 0.36
Nodes (3): EngineerLevelAlignmentTests, _migration_level_length(), _string_length()

### Community 234 - "delete_existing_missed_schedule"
Cohesion: 0.14
Nodes (10): MissedScheduleCreate, MissedScheduleResponse, MissedScheduleUpdate, apply_vishay_schedule_site_scope(), create_missed_schedule(), delete_missed_schedule(), get_engineer_missed_schedules(), get_missed_schedules_paginated() (+2 more)

### Community 236 - "dotOf"
Cohesion: 0.43
Nodes (7): activeIn(), below(), dotOf(), findProject(), lastTouch(), traceFile(), unarmedPage()

### Community 237 - "UUID"
Cohesion: 0.09
Nodes (35): Base, run_migrations(), AuditLog, BulkUpload, CompanySite, FabWaferCapability, Leave, MissedSchedule (+27 more)

### Community 240 - "delete_request_service.py"
Cohesion: 0.11
Nodes (28): DeleteRequest, EngineerDeletionRequest, IonSkillAssessment, IonSkillExperience, IonSkillTool, create_delete_request(), request_engineer_deletion(), DeleteRequestCreate (+20 more)

### Community 243 - "shaderLint"
Cohesion: 0.50
Nodes (4): glslIn(), isGLSL(), lintGLSL(), shaderLint()

## Knowledge Gaps
- **1 isolated node(s):** `{ color, normalizePalette, readPalette, GLSL_LIB }`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1530 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **100 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `User` connect `User` to `schedules.py`, `User`, `export_engineer_credentials`, `client_service.py`, `list_engineer_deletion_requests`, `settings.py`, `resolve_effective_company_id`, `engineer_status_change_request_service.py`, `object_to_dict`, `get_vishay_company_ids`, `sites.py`, `visa_service.py`, `User`, `test_staging_database_guard.py`, `typing`, `is_main_admin`, `Session`, `list_delete_requests`, `TestPaginationAndPerformance`, `list_engineer_status_change_requests`, `log_audit`, `UUID`, `delete_request_service.py`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **Are the 113 inferred relationships involving `User` (e.g. with `migrate_multitenant()` and `check_main_admin()`) actually correct?**
  _`User` has 113 INFERRED edges - model-reasoned connections that need verification._
- **What connects `{ color, normalizePalette, readPalette, GLSL_LIB }` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `EngineerProfilePage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.10868347338935574 - nodes in this community are weakly interconnected._
- **Why does `lib()` connect `lib` to `consistency.mjs`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Are the 41 inferred relationships involving `Engineer` (e.g. with `request_engineer_deletion()` and `generate_engineer_report_summary()`) actually correct?**
  _`Engineer` has 41 INFERRED edges - model-reasoned connections that need verification._
- **Should `schedules.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12307692307692308 - nodes in this community are weakly interconnected._