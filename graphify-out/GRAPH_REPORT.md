# Graph Report - GFO  (2026-12-14)

## Corpus Check
- 641 files · ~1,361,503 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 100 file(s) not represented in the graph (top: .css 86, (none) 5, .example 3)

## Summary
- 5141 nodes · 16240 edges · 212 communities (141 shown, 71 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 731 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `a6b47621`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- EngineerProfilePage.tsx
- VisaPage.tsx
- ClientPortalPage.tsx
- useAuth
- EngineerIonSkillMatrixTab.tsx
- visa_service.py
- company_theme_service.py
- test_f0_4c_silent_noop.py
- client_service.py
- engineer_status_change_request_service.py
- upload.py
- axios.ts
- CompanyContext.tsx
- typing
- ion_skill_service.py
- User
- package.json
- lib
- User
- @tanstack/react-query
- enforce_company_isolation
- io
- engineer_deletion_request_service.py
- test_engineer_matching.py
- engineer_me.py
- shared.js
- diagram.js
- UUID
- inspect_db_metadata.py
- schedule_service.py
- engineer_site_transfer_service.py
- users.py
- alembic_fresh_rds/env.py
- auth_service.py
- get_weekly_review_summary
- scenes/lib.js
- photos.mjs
- performance_service.py
- useSkills.ts
- test_staging_database_guard.py
- log_audit
- FreshRdsInfrastructureTests
- compilerOptions
- site_access_service.py
- test_f0_migration.py
- compilerOptions
- index.ts
- TestPaginationAndPerformance
- delete_requests.py
- App.tsx
- clamp
- SharePointServiceError
- test_fresh_rds_schema_migrations.py
- .oxlintrc.json
- Settings
- make-posters.mjs
- tsconfig.json
- vercel.json
- consistency.mjs
- pathlib
- shader
- icons.mjs
- WeeklyReviewPage.tsx
- dotted-globe/effect.js
- build.js
- get_company_operational_alerts
- AST
- resolve_effective_company_id
- test_f0_2_env_compatibility.py
- _Rows
- get_accessible_site_ids
- start.mjs
- useSchedule.ts
- test_phase5g1_remaining_site_isolation.py
- list_engineer_deletion_requests
- fx.js
- copy-lint.mjs
- validate_phone_val
- pick.js
- read_company_operational_alerts
- get_weekly_review
- UUID
- photo.js
- gate.mjs
- bake.mjs
- ref_node_fs
- moments.mjs
- browserChecks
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
- staticChecks
- motion.js
- norm
- soft-light-bars/effect.js
- photoGL
- sleep
- create_deployment_diary
- runSweep
- deal.mjs
- test_vishay_engineer_directory.py
- product-render/auto.js
- withLoop
- die
- stage
- mountProduct
- bakeDraw
- line-engraving/effect.js
- layout.js
- block
- product-turntable/object.js
- scripts
- applyFlags
- halftone-screen/effect.js
- ruled-grounds/effect.js
- init
- browserChecks
- gradient-mesh/effect.js
- s
- painterly-landscape/effect.js
- refsOf
- film-light-leak/effect.js
- god-rays/effect.js
- prism-dispersion/effect.js
- _scenes/auto.js
- aurora-curtains/effect.js
- silk-folds/effect.js
- print-globe/object.js
- dotOf
- _print-core/auto.js
- sqlalchemy
- picture-develops/moment.js
- Schedule
- shaderLint
- photo-chapters/moment.js
- chat/fragment.js
- word-highlight/moment.js
- { color, normalizePalette, readPalette, GLSL_LIB }

## God Nodes (most connected - your core abstractions)
1. `User` - 218 edges
2. `lib()` - 148 edges
3. `Engineer` - 145 edges
4. `Company` - 125 edges
5. `enforce_company_isolation()` - 97 edges
6. `useCompany()` - 92 edges
7. `react` - 92 edges
8. `useAuth()` - 86 edges
9. `Schedule` - 77 edges
10. `Button()` - 77 edges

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

## Communities (212 total, 71 thin omitted)

### Community 0 - "EngineerProfilePage.tsx"
Cohesion: 0.07
Nodes (104): clsx, lucide-react, react, react-router-dom, tailwind-merge, AddPerformanceModal(), EmptyState(), EmptyStateProps (+96 more)

### Community 1 - "VisaPage.tsx"
Cohesion: 0.25
Nodes (16): useExpiringVisas(), useProgressiveVisa(), useRenewVisa(), useUpdateVisaCommentStatus(), useVisaDetail(), createVisaRecord(), deleteVisaRecord(), getEngineerVisas() (+8 more)

### Community 2 - "ClientPortalPage.tsx"
Cohesion: 0.05
Nodes (65): ClientCompanyDetailModal(), ClientCompanyDetailModalProps, ClientCompanyShowcase(), ClientCompanyShowcaseProps, ClientDeploymentSection(), ClientDeploymentSectionProps, ClientExpertiseSection(), ClientExpertiseSectionProps (+57 more)

### Community 3 - "useAuth"
Cohesion: 0.07
Nodes (64): AddPerformanceModalProps, ErrorState(), CardSkeleton(), LoadingSkeletonProps, NotificationToastContainer(), StatCard(), StatCardProps, DeploymentDiarySection() (+56 more)

### Community 4 - "EngineerIonSkillMatrixTab.tsx"
Cohesion: 0.09
Nodes (58): react-dom, DeleteRequestModal(), DeleteRequestModalProps, EngineerIonSkillMatrixTab(), formatDateShort(), AssessmentDraft, IonAddEditExperienceModal(), IonAddEditExperienceModalProps (+50 more)

### Community 5 - "visa_service.py"
Cohesion: 0.08
Nodes (19): read_visas(), update_visa_comment_status(), UserOwnerSummary, VisaCommentStatusUpdate, VisaCommentUpdate, VisaCreate, VisaResponse, VisaUpdate (+11 more)

### Community 6 - "company_theme_service.py"
Cohesion: 0.08
Nodes (20): create_company_endpoint(), delete_company_endpoint(), read_companies(), update_company_endpoint(), update_company_theme(), CompanyCreate, CompanyResponse, CompanyUpdate (+12 more)

### Community 7 - "test_f0_4c_silent_noop.py"
Cohesion: 0.16
Nodes (4): _Connection, FreshRdsSilentNoopTests, _load_pure_environment_namespace(), _Rows

### Community 9 - "client_service.py"
Cohesion: 0.08
Nodes (41): get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_expertise(), get_client_geography(), get_client_overview(), get_client_workforce(), ClientAuthorizedCompany (+33 more)

### Community 10 - "engineer_status_change_request_service.py"
Cohesion: 0.17
Nodes (13): EngineerStatusChangeRequest, approve_status_change_request(), list_engineer_status_change_requests(), reject_status_change_request(), request_engineer_status_change(), EngineerStatusChangeRequestCreate, EngineerStatusChangeRequestResponse, EngineerStatusChangeRequestReview (+5 more)

### Community 11 - "upload.py"
Cohesion: 0.08
Nodes (36): BulkUpload, bulk_upload(), clean_val(), get_upload_detail(), get_upload_history(), map_engineer_header(), norm_date(), norm_str() (+28 more)

### Community 12 - "axios.ts"
Cohesion: 0.07
Nodes (36): @tanstack/react-query, FileUpload(), EngineerIndividualReportViewProps, useDashboard(), useApproveEngineerDeletionRequest(), useEngineerDeletionRequests(), useRejectEngineerDeletionRequest(), useRequestEngineerDeletion() (+28 more)

### Community 13 - "CompanyContext.tsx"
Cohesion: 0.06
Nodes (55): COUNTRY_OPTIONS, FAMILIES_BY_PROCESS, FindEngineerMatchDrawer(), FindEngineerMatchDrawerProps, PROCESS_OPTIONS, PRODUCTS_BY_FAMILY, applyEngineerTheme(), applyThemePreset() (+47 more)

### Community 14 - "typing"
Cohesion: 0.06
Nodes (24): get_db(), global_exception_handler(), read_root(), get_db_health(), get_health(), CompanySettingsResponse, CompanySettingsUpdateRequest, MissedScheduleCreate (+16 more)

### Community 15 - "ion_skill_service.py"
Cohesion: 0.12
Nodes (24): IonSkillAssessment, IonSkillExperience, IonEngineerCurrentSkillItem, IonEngineerSkillSummaryResponse, IonSkillAssessmentCreateItem, IonSkillAssessmentResponse, IonSkillAssessmentUpdateItem, IonSkillExperienceCreate (+16 more)

### Community 16 - "User"
Cohesion: 0.15
Nodes (33): Company, Engineer, User, refresh(), test_engineer_deletion_requests_flow(), create_access_token(), get_password_hash(), run_all_upload_tests() (+25 more)

### Community 17 - "package.json"
Cohesion: 0.06
Nodes (39): allowScripts, esbuild@0.25.12, dependencies, axios@^1.8.2, clsx@^2.1.1, framer-motion@^12.4.10, lucide-react@^0.479.0, react@^18.3.1 (+31 more)

### Community 18 - "lib"
Cohesion: 0.06
Nodes (135): lib(), add(), arrive(), audit(), backdrop(), barRoot(), beneath(), bordered() (+127 more)

### Community 19 - "User"
Cohesion: 0.07
Nodes (30): create_user_admin(), get_admin_overview(), get_all_users(), update_user_admin(), get_audit_logs(), batch_provision_and_export_credentials(), generate_temporary_password(), verify_password() (+22 more)

### Community 20 - "@tanstack/react-query"
Cohesion: 0.09
Nodes (35): AppLayout(), Header(), HeaderProps, Sidebar(), SidebarProps, CompanyThemeSection(), CompanyThemeSectionProps, ThemePreset (+27 more)

### Community 21 - "enforce_company_isolation"
Cohesion: 0.10
Nodes (16): create_new_deployment_diary(), read_deployment_diaries(), read_single_deployment_diary(), update_existing_deployment_diary(), create_ion_experience(), delete_ion_assessment(), delete_ion_experience(), get_company_ion_skills_summary() (+8 more)

### Community 22 - "io"
Cohesion: 0.18
Nodes (19): AuditLog, create_test_excel_bytes(), create_test_excel_bytes(), get_auth_token(), test_upload_photo_cross_company_rejection(), test_upload_photo_invalid_file_format(), test_upload_photo_oversized_file(), test_upload_photo_sharepoint_failure_rolls_back() (+11 more)

### Community 23 - "engineer_deletion_request_service.py"
Cohesion: 0.29
Nodes (11): DeleteRequest, EngineerDeletionRequest, request_engineer_deletion(), EngineerDeletionRequestCreate, EngineerDeletionRequestResponse, EngineerDeletionRequestReview, approve_deletion_request(), create_deletion_request() (+3 more)

### Community 24 - "test_engineer_matching.py"
Cohesion: 0.14
Nodes (14): EngineerMatchItem, EngineerMatchRequest, EngineerMatchResponse, evaluate_engineer_match(), match_engineers(), normalize_country(), resolve_taxonomy(), test_match_engineers_service_tenant_isolation_and_overlap() (+6 more)

### Community 25 - "engineer_me.py"
Cohesion: 0.05
Nodes (31): ContactUpdatePayload, create_my_pto_request(), create_my_skill(), delete_my_skill(), get_current_engineer_profile(), get_my_current_schedule(), get_my_leaves(), get_my_next_schedule() (+23 more)

### Community 26 - "shared.js"
Cohesion: 0.06
Nodes (93): init(), PARAMS, init(), PARAMS, DATA, FULL, init(), MONTHS (+85 more)

### Community 27 - "diagram.js"
Cohesion: 0.05
Nodes (46): api, auto(), axesOf(), CAPS, clamp(), cleanName(), Diagram, ease() (+38 more)

### Community 28 - "UUID"
Cohesion: 0.15
Nodes (10): create_schedule_missed_schedule(), create_schedule_travel(), mark_schedule_comment_addressed(), read_schedule_missed_schedules(), read_schedule_performance(), read_schedule_readiness(), read_schedule_travel(), read_schedules() (+2 more)

### Community 29 - "inspect_db_metadata.py"
Cohesion: 0.05
Nodes (49): main(), _module_level_nodes(), visit(), _terminal_name(), _approved_query(), _collect_aggregates(), _collect_alembic_version(), _collect_constraints() (+41 more)

### Community 30 - "schedule_service.py"
Cohesion: 0.16
Nodes (10): ScheduleUpdate, complete_engineer_training_workflow(), validate_schedule_readiness_and_mobility(), create_schedule(), delete_schedule(), get_engineer_schedules(), get_schedule_readiness(), get_schedules_paginated() (+2 more)

### Community 31 - "engineer_site_transfer_service.py"
Cohesion: 0.10
Nodes (35): EngineerSiteTransferRequest, approve_transfer_request(), cancel_transfer_request(), create_transfer_request(), get_transfer_request(), list_transfer_requests(), reject_transfer_request(), EngineerSiteTransferRequestCreate (+27 more)

### Community 32 - "users.py"
Cohesion: 0.13
Nodes (20): get_accessible_companies(), get_me(), login(), logout(), check_global_admin(), create_new_user(), delete_user_account(), get_all_users() (+12 more)

### Community 33 - "alembic_fresh_rds/env.py"
Cohesion: 0.07
Nodes (33): _all_script_revisions(), _catalog_inventory(), _fresh_upgrade_steps(), FreshRdsConfigurationError, FreshRdsTarget, load_target_configuration(), _migration_attributes(), _normalize_attnums() (+25 more)

### Community 34 - "auth_service.py"
Cohesion: 0.07
Nodes (53): get_company_theme(), get_dashboard(), complete_engineer_training(), create_engineer(), create_engineer_leave(), create_engineer_schedule(), create_engineer_skill(), create_engineer_visa() (+45 more)

### Community 35 - "get_weekly_review_summary"
Cohesion: 0.07
Nodes (17): get_tier_progression_tasks(), review_tier_progression_task(), ReviewTaskBase, ReviewTaskCreate, ReviewTaskResponse, ReviewTaskReview, MissingFeedbackItem, OverdueActionItem (+9 more)

### Community 36 - "scenes/lib.js"
Cohesion: 0.08
Nodes (49): destroy(), cloudCanvas(), mount(), mount(), mount(), mount(), mount(), mount() (+41 more)

### Community 37 - "photos.mjs"
Cohesion: 0.06
Nodes (69): ALIAS, argv, byId, cmdPath(), craftFits(), craftOf(), CRAFTS, credit() (+61 more)

### Community 38 - "performance_service.py"
Cohesion: 0.08
Nodes (18): PerformanceCreate, PerformanceUpdate, TravelCreate, TravelUpdate, apply_vishay_schedule_site_scope(), get_missed_schedules_paginated(), create_performance(), delete_performance() (+10 more)

### Community 39 - "useSkills.ts"
Cohesion: 0.32
Nodes (12): useCreateSkill(), useDeleteSkill(), useEngineerSkills(), useSkillDetail(), useUpdateSkill(), createSkill(), deleteSkill(), getEngineerSkills() (+4 more)

### Community 40 - "test_staging_database_guard.py"
Cohesion: 0.08
Nodes (28): verify_local_staging_database(), check_main_admin(), create_user(), export_engineer_credentials(), get_admin_overview(), get_audit_logs(), list_users(), update_user() (+20 more)

### Community 41 - "log_audit"
Cohesion: 0.05
Nodes (27): delete_existing_deployment_diary(), delete_existing_leave(), read_leaves(), update_existing_leave(), delete_existing_missed_schedule(), read_missed_schedules(), update_existing_missed_schedule(), create_new_performance() (+19 more)

### Community 42 - "FreshRdsInfrastructureTests"
Cohesion: 0.08
Nodes (3): _CatalogConnection, FreshRdsInfrastructureTests, _load_pure_environment_namespace()

### Community 43 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 44 - "site_access_service.py"
Cohesion: 0.10
Nodes (31): change_site_access(), create_site_access(), list_eligible_site_access_users(), list_my_sites(), list_site_access(), list_site_capabilities(), list_sites(), revoke_site_access() (+23 more)

### Community 46 - "test_f0_migration.py"
Cohesion: 0.32
Nodes (5): _calls(), _columns(), F0MigrationTests, _literal(), _tree()

### Community 47 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 48 - "index.ts"
Cohesion: 0.05
Nodes (76): EngineerIonSkillMatrixTabProps, useCreateEngineer(), useDeleteEngineer(), useEngineerDetail(), useLeaveDetail(), usePerformanceDetail(), useTravelDetail(), cacheEngineers() (+68 more)

### Community 50 - "delete_requests.py"
Cohesion: 0.21
Nodes (7): approve_delete_request(), list_delete_requests(), reject_delete_request(), DeleteRequestCreate, DeleteRequestResponse, Config, DeleteRequestReview

### Community 51 - "App.tsx"
Cohesion: 0.07
Nodes (46): App(), queryClient, ErrorBoundary, Props, State, AdminRoute(), ClientRoute(), EngineerRoute() (+38 more)

### Community 53 - "clamp"
Cohesion: 0.19
Nodes (20): clamp(), cssHex(), filmicInv(), filmicJs(), fromOklab(), gam22(), groundPalette(), hexRgb() (+12 more)

### Community 56 - "test_fresh_rds_schema_migrations.py"
Cohesion: 0.33
Nodes (5): _calls(), _columns_and_fks(), _files_by_tree(), FreshRdsSchemaMigrationTests, _literal()

### Community 58 - ".oxlintrc.json"
Cohesion: 0.33
Nodes (5): plugins, rules, react/only-export-components, react/rules-of-hooks, $schema

### Community 61 - "make-posters.mjs"
Cohesion: 0.11
Nodes (14): args, child, guard, here, kill(), MIME, opt(), portFile (+6 more)

### Community 67 - "consistency.mjs"
Cohesion: 0.03
Nodes (56): argv, asJson, AUDIENCE, BANNED, BUSY_EDGE, BUSY_RNG, CATEGORY, CHECKS (+48 more)

### Community 68 - "pathlib"
Cohesion: 0.12
Nodes (6): B4B073DeletionWorkflowTests, _function_source(), _read(), EngineerLevelAlignmentTests, _migration_level_length(), _string_length()

### Community 69 - "shader"
Cohesion: 0.06
Nodes (56): mount(), params, tones(), uniforms(), mount(), params, tones(), uniforms() (+48 more)

### Community 70 - "icons.mjs"
Cohesion: 0.08
Nodes (54): ALIAS, argv, CACHE, checkCmd(), clean(), colours(), contentBox(), fetchCached() (+46 more)

### Community 71 - "WeeklyReviewPage.tsx"
Cohesion: 0.26
Nodes (13): useReviewTierProgression(), useTierProgressionTasks(), useWeeklyReview(), WeeklyReviewPage(), getTierProgressionTasks(), isValidUUID(), mapReviewTask(), reviewTierProgressionTask() (+5 more)

### Community 72 - "dotted-globe/effect.js"
Cohesion: 0.08
Nodes (55): CITIES, earthSampler(), easeInOut(), easeOut(), fib(), hueIn(), LAKES, LAND (+47 more)

### Community 73 - "build.js"
Cohesion: 0.08
Nodes (50): add(), AXES, axisAngle(), axisOf(), build(), BUILTIN, checkSpec(), colorOf() (+42 more)

### Community 74 - "get_company_operational_alerts"
Cohesion: 0.07
Nodes (34): check_not_engineer(), export_report_csv(), read_category_report(), read_deployments_by_country_report(), read_escalations_report(), read_feedback_report(), read_reports_summary(), ActionChecklistItem (+26 more)

### Community 75 - "AST"
Cohesion: 0.24
Nodes (5): _all_field_foreign_keys(), B4B07SourceConsistencyTests, _field_foreign_keys(), _foreign_keys(), _read()

### Community 77 - "resolve_effective_company_id"
Cohesion: 0.17
Nodes (5): check_settings_admin(), get_company_settings_by_id(), get_current_user_company_settings(), resolve_effective_company_id(), update_settings()

### Community 80 - "test_f0_2_env_compatibility.py"
Cohesion: 0.31
Nodes (3): FreshRdsEnvironmentCompatibilityTests, execute(), _without_execution_entrypoint()

### Community 82 - "_Rows"
Cohesion: 0.12
Nodes (3): _IdentityConnection, _Rows, _sha256()

### Community 86 - "get_accessible_site_ids"
Cohesion: 0.27
Nodes (6): _FakeDb, _ScalarResult, test_client_and_viewer_are_read_only_company_wide_for_vishay(), test_explicit_access_requires_active_write_row_for_write_scope(), test_manager_gets_all_active_vishay_sites_without_site_rows(), _user()

### Community 87 - "start.mjs"
Cohesion: 0.05
Nodes (45): ALIAS, allTypes, args, axisOrder(), axisVal(), block(), buttonInk(), dealTypes() (+37 more)

### Community 88 - "useSchedule.ts"
Cohesion: 0.17
Nodes (20): isVishayCompany(), SiteContext, SiteContextValue, SiteProvider(), useMarkScheduleCommentAddressed(), useScheduleDetail(), useSchedules, useUpdateScheduleCommentStatus() (+12 more)

### Community 89 - "test_phase5g1_remaining_site_isolation.py"
Cohesion: 0.22
Nodes (7): C11ApplicationCompatibilityTests, _source(), read(), test_admin_restrictions_remain_explicit(), test_engineer_and_schedule_record_guards_cover_remaining_detail_mutations(), test_remaining_list_and_aggregate_layers_use_site_scope(), test_sensitive_router_paths_resolve_authoritative_scope_or_write_guard()

### Community 93 - "list_engineer_deletion_requests"
Cohesion: 0.27
Nodes (3): approve_deletion_request(), list_engineer_deletion_requests(), reject_deletion_request()

### Community 95 - "fx.js"
Cohesion: 0.07
Nodes (45): BASE_UNIFORMS, CALM_SPOTS, clamp(), compose(), cssToHex(), DEFAULT_PALETTE, enforceBudget(), FOCAL (+37 more)

### Community 96 - "copy-lint.mjs"
Cohesion: 0.07
Nodes (47): APART, args, attrOf(), BLOCK, brandsOf(), CAST, CAST_CO, clip() (+39 more)

### Community 98 - "validate_phone_val"
Cohesion: 0.27
Nodes (5): EngineerCreate, EngineerResponse, EngineerUpdate, validate_email_val(), validate_phone_val()

### Community 103 - "pick.js"
Cohesion: 0.28
Nodes (12): clashes(), dealable(), filterEffects(), fitsKind(), kindOf(), KINDS, parseSlot(), pick() (+4 more)

### Community 104 - "read_company_operational_alerts"
Cohesion: 0.33
Nodes (3): read_company_operational_alerts(), read_engineer_operational_alerts(), read_schedule_operational_alerts()

### Community 111 - "UUID"
Cohesion: 0.36
Nodes (8): create_engineer(), delete_engineer(), _engineer_deletion_blockers(), get_engineer_by_id(), get_engineer_filter_options(), get_engineer_report_data(), get_engineers(), get_engineers_paginated()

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

### Community 117 - "browserChecks"
Cohesion: 0.40
Nodes (6): browserChecks(), copyChecks(), errLine(), left(), parseJson(), rmProfile()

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

### Community 138 - "staticChecks"
Cohesion: 0.40
Nodes (6): codeOnly(), hashOf(), kitIndex(), kitTwin(), norm(), staticChecks()

### Community 139 - "motion.js"
Cohesion: 0.19
Nodes (19): boxOf(), counts(), enter(), enterSteps(), fontsIn(), hostOf(), init(), jump() (+11 more)

### Community 140 - "norm"
Cohesion: 0.15
Nodes (18): addressMod, areaMod, basicsMod, CDP, copyChecks(), copyTerms(), holds(), holdsAny() (+10 more)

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
Nodes (10): DeploymentDiaryCreate, DeploymentDiaryResponse, DeploymentDiaryUpdate, create_deployment_diary(), delete_deployment_diary(), enrich_diary_metadata(), get_active_schedules_for_engineer(), get_deployment_diaries() (+2 more)

### Community 146 - "runSweep"
Cohesion: 0.67
Nodes (4): bySev(), clean(), lostFindings(), runSweep()

### Community 147 - "deal.mjs"
Cohesion: 0.15
Nodes (16): args, darkIds(), dealOnce(), draw(), fits(), HAS, here, hero (+8 more)

### Community 148 - "test_vishay_engineer_directory.py"
Cohesion: 0.21
Nodes (5): _CapturingDb, _EmptyResult, _query(), test_company_wide_vishay_directory_includes_unassigned_engineers(), test_site_scoped_vishay_directory_does_not_expand_to_unassigned_engineers()

### Community 150 - "product-render/auto.js"
Cohesion: 0.19
Nodes (15): apply(), ATTRS, cache, claimed, json(), mountAll(), optsOf(), placeOf() (+7 more)

### Community 151 - "withLoop"
Cohesion: 0.20
Nodes (10): init(), init(), DATA, init(), PREV, isStill(), withLoop(), init() (+2 more)

### Community 152 - "die"
Cohesion: 0.27
Nodes (9): CDP, die(), findChrome(), inProject(), launch(), perf(), serve(), shot() (+1 more)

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

### Community 160 - "block"
Cohesion: 0.21
Nodes (14): allow(), applyWaivers(), block(), errorReason(), guard, killTree(), readJson(), readLedger() (+6 more)

### Community 161 - "product-turntable/object.js"
Cohesion: 0.21
Nodes (11): CAM, cross(), dot(), fitCamera(), FORMS, LABELS, NAMES, norm() (+3 more)

### Community 162 - "scripts"
Cohesion: 0.50
Nodes (4): scripts, build, dev, preview

### Community 163 - "applyFlags"
Cohesion: 0.40
Nodes (6): applyFlags(), fileAt(), findPage(), isUrl(), kindArg(), slash()

### Community 164 - "halftone-screen/effect.js"
Cohesion: 0.38
Nodes (10): clamp(), f1(), fallback(), inks(), layout(), lin(), mount(), params (+2 more)

### Community 165 - "ruled-grounds/effect.js"
Cohesion: 0.38
Nodes (10): clean(), fallback(), geometry(), inBand(), lightAt(), mount(), params, step() (+2 more)

### Community 167 - "init"
Cohesion: 0.18
Nodes (5): init(), init(), done(), init(), POINTER_SVG

### Community 168 - "browserChecks"
Cohesion: 0.33
Nodes (6): freshProfile(), inProject(), opt(), profileBase(), roundsArg(), str()

### Community 169 - "gradient-mesh/effect.js"
Cohesion: 0.33
Nodes (9): ADD, at(), DEAL, L(), mount(), params, sat(), tones() (+1 more)

### Community 171 - "painterly-landscape/effect.js"
Cohesion: 0.42
Nodes (8): at(), grainLayer(), L(), mount(), params, sat(), tones(), uniforms()

### Community 172 - "refsOf"
Cohesion: 0.22
Nodes (9): attrs(), cssRefs(), jsRefs(), kindOf(), local(), metas(), refsOf(), stripRef() (+1 more)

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

### Community 179 - "aurora-curtains/effect.js"
Cohesion: 0.52
Nodes (6): at(), L(), mount(), params, tones(), uniforms()

### Community 180 - "silk-folds/effect.js"
Cohesion: 0.52
Nodes (6): cool(), mount(), params, sheenTurn(), tones(), uniforms()

### Community 182 - "dotOf"
Cohesion: 0.47
Nodes (6): activeIn(), below(), dotOf(), findProject(), lastTouch(), unarmedPage()

### Community 183 - "_print-core/auto.js"
Cohesion: 0.47
Nodes (5): claimed, json(), mountAll(), placeOf(), prints

### Community 184 - "sqlalchemy"
Cohesion: 0.05
Nodes (25): get_safe_database_url(), run_migrations_offline(), run_migrations_online(), downgrade(), upgrade(), upgrade(), upgrade(), upgrade() (+17 more)

### Community 188 - "Schedule"
Cohesion: 0.18
Nodes (22): Leave, MissedSchedule, Performance, Schedule, Skill, Travel, Visa, create_delete_request() (+14 more)

### Community 191 - "shaderLint"
Cohesion: 0.50
Nodes (4): glslIn(), isGLSL(), lintGLSL(), shaderLint()

## Knowledge Gaps
- **1 isolated node(s):** `{ color, normalizePalette, readPalette, GLSL_LIB }`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1467 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **71 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `lib()` connect `lib` to `consistency.mjs`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Are the 113 inferred relationships involving `User` (e.g. with `migrate_multitenant()` and `check_main_admin()`) actually correct?**
  _`User` has 113 INFERRED edges - model-reasoned connections that need verification._
- **What connects `{ color, normalizePalette, readPalette, GLSL_LIB }` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `EngineerProfilePage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.07193515704154002 - nodes in this community are weakly interconnected._
- **Why does `User` connect `User` to `visa_service.py`, `company_theme_service.py`, `datetime`, `client_service.py`, `engineer_status_change_request_service.py`, `upload.py`, `typing`, `ion_skill_service.py`, `User`, `enforce_company_isolation`, `io`, `engineer_deletion_request_service.py`, `engineer_me.py`, `engineer_site_transfer_service.py`, `users.py`, `auth_service.py`, `test_staging_database_guard.py`, `log_audit`, `site_access_service.py`, `TestPaginationAndPerformance`, `delete_requests.py`, `sqlalchemy`, `Schedule`, `get_company_operational_alerts`, `resolve_effective_company_id`, `test_engineer_search_advanced.py`, `list_engineer_deletion_requests`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Are the 51 inferred relationships involving `lib()` (e.g. with `arrive()` and `audit()`) actually correct?**
  _`lib()` has 51 INFERRED edges - model-reasoned connections that need verification._
- **Should `ClientPortalPage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.05070028011204482 - nodes in this community are weakly interconnected._