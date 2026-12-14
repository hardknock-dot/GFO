# Graph Report - GFO  (2026-12-14)

## Corpus Check
- 641 files · ~1,361,474 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 100 file(s) not represented in the graph (top: .css 86, (none) 5, .example 3)

## Summary
- 5141 nodes · 16232 edges · 220 communities (145 shown, 75 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 731 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `eaf825c3`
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
- EngineersPage.tsx
- client_service.py
- delete_request_service.py
- upload.py
- index.ts
- CompanyContext.tsx
- datetime
- ion_skill_service.py
- Engineer
- package.json
- lib
- User
- @tanstack/react-query
- client_service.py
- get_engineer_and_verify
- sites.py
- test_engineer_matching.py
- get_current_engineer_profile
- shared.js
- diagram.js
- UUID
- inspect_db_metadata.py
- schedule_service.py
- engineer_site_transfer_service.py
- users.py
- alembic_fresh_rds/env.py
- User
- get_weekly_review_summary
- scenes/lib.js
- photos.mjs
- delete_existing_travel
- useSkills.ts
- test_staging_database_guard.py
- enforce_company_isolation
- FreshRdsInfrastructureTests
- compilerOptions
- site_access_service.py
- test_f0_migration.py
- compilerOptions
- useSchedule.ts
- TestPaginationAndPerformance
- performance_service.py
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
- unittest
- shader
- icons.mjs
- WeeklyReviewPage.tsx
- dotted-globe/effect.js
- build.js
- get_company_operational_alerts
- AST
- test_f0_2_env_compatibility.py
- _Rows
- UUID
- get_accessible_site_ids
- start.mjs
- SiteContext.tsx
- pathlib
- fx.js
- copy-lint.mjs
- validate_phone_val
- pick.js
- test_phase5g1_remaining_site_isolation.py
- ast
- UUID
- photo.js
- gate.mjs
- bake.mjs
- ref_node_fs
- moments.mjs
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
- check_startup_side_effects.py
- motion.js
- norm
- pick
- soft-light-bars/effect.js
- photoGL
- sleep
- create_deployment_diary
- create_leave
- deal.mjs
- test_vishay_engineer_directory.py
- dashboard_service.py
- product-render/auto.js
- withLoop
- die
- stage
- mountProduct
- bakeDraw
- line-engraving/effect.js
- create_skill
- layout.js
- useLeaves.ts
- block
- product-turntable/object.js
- scripts
- staticChecks
- halftone-screen/effect.js
- ruled-grounds/effect.js
- update_my_schedule_comments
- init
- browserChecks
- gradient-mesh/effect.js
- s
- painterly-landscape/effect.js
- refsOf
- film-light-leak/effect.js
- god-rays/effect.js
- prism-dispersion/effect.js
- creditsCmd
- _scenes/auto.js
- list
- aurora-curtains/effect.js
- silk-folds/effect.js
- print-globe/object.js
- dotOf
- _print-core/auto.js
- sqlalchemy
- create_my_pto_request
- picture-develops/moment.js
- delete_my_skill
- update_my_skill
- 0001_add_engineer_account_fields.py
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

## Communities (220 total, 75 thin omitted)

### Community 0 - "EngineerProfilePage.tsx"
Cohesion: 0.10
Nodes (78): AddPerformanceModal(), EngineerPhotoUploadModal(), GlobalSearch(), Column, Table(), DatePicker, Dropdown, Modal() (+70 more)

### Community 1 - "VisaPage.tsx"
Cohesion: 0.26
Nodes (15): useExpiringVisas(), useRenewVisa(), useUpdateVisaCommentStatus(), useVisaDetail(), createVisaRecord(), deleteVisaRecord(), getEngineerVisas(), getExpiringVisas() (+7 more)

### Community 2 - "ClientPortalPage.tsx"
Cohesion: 0.05
Nodes (60): ClientCompanyDetailModal(), ClientCompanyDetailModalProps, ClientCompanyShowcase(), ClientCompanyShowcaseProps, ClientDeploymentSection(), ClientDeploymentSectionProps, ClientExpertiseSection(), ClientExpertiseSectionProps (+52 more)

### Community 3 - "useAuth"
Cohesion: 0.13
Nodes (40): NotificationToastContainer(), useAuth(), useCreateEngineerMeLeave(), useCreateEngineerMeSkill(), useDeleteEngineerMeSkill(), useEngineerMe(), useEngineerMeCurrentSchedule(), useEngineerMeNextSchedule() (+32 more)

### Community 4 - "EngineerIonSkillMatrixTab.tsx"
Cohesion: 0.08
Nodes (61): react-dom, DeleteRequestModal(), DeleteRequestModalProps, EngineerIonSkillMatrixTab(), formatDateShort(), AssessmentDraft, IonAddEditExperienceModal(), IonAddEditExperienceModalProps (+53 more)

### Community 5 - "visa_service.py"
Cohesion: 0.12
Nodes (15): delete_existing_visa(), read_visas(), update_existing_visa(), update_visa_comment_status(), UserOwnerSummary, VisaCommentStatusUpdate, VisaCommentUpdate, VisaCreate (+7 more)

### Community 6 - "company_theme_service.py"
Cohesion: 0.08
Nodes (22): CompanyThemeSettings, create_company_endpoint(), delete_company_endpoint(), read_companies(), update_company_endpoint(), get_company_theme(), update_company_theme(), CompanyCreate (+14 more)

### Community 7 - "test_f0_4c_silent_noop.py"
Cohesion: 0.16
Nodes (4): _Connection, FreshRdsSilentNoopTests, _load_pure_environment_namespace(), _Rows

### Community 8 - "EngineersPage.tsx"
Cohesion: 0.10
Nodes (40): COUNTRY_OPTIONS, FAMILIES_BY_PROCESS, FindEngineerMatchDrawer(), FindEngineerMatchDrawerProps, PROCESS_OPTIONS, PRODUCTS_BY_FAMILY, EngineerIonSkillMatrixTabProps, useApproveEngineerDeletionRequest() (+32 more)

### Community 9 - "client_service.py"
Cohesion: 0.16
Nodes (13): get_authorized_scope(), get_client_authorized_companies(), get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_geography(), get_client_overview(), get_client_workforce() (+5 more)

### Community 10 - "delete_request_service.py"
Cohesion: 0.06
Nodes (46): DeleteRequest, EngineerDeletionRequest, EngineerStatusChangeRequest, approve_delete_request(), create_delete_request(), list_delete_requests(), reject_delete_request(), approve_deletion_request() (+38 more)

### Community 11 - "upload.py"
Cohesion: 0.13
Nodes (20): BulkUpload, bulk_upload(), clean_val(), get_upload_detail(), get_upload_history(), norm_date(), norm_str(), norm_uuid() (+12 more)

### Community 12 - "index.ts"
Cohesion: 0.05
Nodes (56): @tanstack/react-query, DeploymentDiarySection(), DeploymentDiarySectionProps, FileUpload(), useDashboard(), useCreateDeploymentDiary(), useDeleteDeploymentDiary(), useDeploymentDiaries() (+48 more)

### Community 13 - "CompanyContext.tsx"
Cohesion: 0.05
Nodes (68): getPathBounds(), WorldMapDistribution(), WorldMapDistributionProps, EngineerIndividualReportViewProps, applyEngineerTheme(), applyThemePreset(), AXCELIS_CCS_THEME, AXCELIS_THEME (+60 more)

### Community 14 - "datetime"
Cohesion: 0.07
Nodes (50): get_db(), Leave, MissedSchedule, Performance, Skill, Travel, Visa, generate_engineer_report_summary() (+42 more)

### Community 15 - "ion_skill_service.py"
Cohesion: 0.13
Nodes (25): IonSkillAssessment, IonSkillExperience, IonSkillTool, IonEngineerCurrentSkillItem, IonEngineerSkillSummaryResponse, IonSkillAssessmentCreateItem, IonSkillAssessmentResponse, IonSkillAssessmentUpdateItem (+17 more)

### Community 16 - "Engineer"
Cohesion: 0.07
Nodes (57): global_exception_handler(), run_migration(), migrate_multitenant(), AuditLog, Company, Engineer, Schedule, UserCompany (+49 more)

### Community 17 - "package.json"
Cohesion: 0.07
Nodes (38): allowScripts, esbuild@0.25.12, dependencies, axios@^1.8.2, clsx@^2.1.1, framer-motion@^12.4.10, lucide-react@^0.479.0, react@^18.3.1 (+30 more)

### Community 18 - "lib"
Cohesion: 0.06
Nodes (135): lib(), add(), arrive(), audit(), backdrop(), barRoot(), beneath(), bordered() (+127 more)

### Community 19 - "User"
Cohesion: 0.05
Nodes (36): check_main_admin(), create_user(), export_engineer_credentials(), get_admin_overview(), get_audit_logs(), list_users(), update_user(), create_user_admin() (+28 more)

### Community 20 - "@tanstack/react-query"
Cohesion: 0.14
Nodes (20): AppLayout(), Header(), HeaderProps, Sidebar(), SidebarProps, filterAlertsBySettings(), useCompanyOperationalAlerts(), useEngineerOperationalAlerts() (+12 more)

### Community 21 - "client_service.py"
Cohesion: 0.21
Nodes (21): ClientAuthorizedCompany, ClientCompanyDetailResponse, ClientCompanyShowcaseItem, ClientDeploymentsResponse, ClientExpertiseResponse, ClientGeographyResponse, ClientKpiStats, ClientOverviewResponse (+13 more)

### Community 22 - "get_engineer_and_verify"
Cohesion: 0.27
Nodes (16): update_existing_engineer(), enforce_engineer_self_service(), enforce_record_site_access(), get_engineer_and_verify(), get_leave_and_verify(), get_missed_schedule_and_verify(), get_performance_and_verify(), get_schedule_and_verify() (+8 more)

### Community 23 - "sites.py"
Cohesion: 0.16
Nodes (19): read_root(), get_db_health(), get_health(), change_site_access(), create_site_access(), list_eligible_site_access_users(), list_my_sites(), list_site_access() (+11 more)

### Community 24 - "test_engineer_matching.py"
Cohesion: 0.15
Nodes (12): EngineerMatchRequest, evaluate_engineer_match(), match_engineers(), normalize_country(), resolve_taxonomy(), test_match_engineers_service_tenant_isolation_and_overlap(), test_matching_scenarios_a_to_e(), test_process_and_family_level_reqs_l_m() (+4 more)

### Community 25 - "get_current_engineer_profile"
Cohesion: 0.15
Nodes (10): get_current_engineer_profile(), get_my_current_schedule(), get_my_leaves(), get_my_next_schedule(), get_my_performance(), get_my_profile(), get_my_reports_summary(), get_my_schedules() (+2 more)

### Community 26 - "shared.js"
Cohesion: 0.06
Nodes (93): init(), PARAMS, init(), PARAMS, DATA, FULL, init(), MONTHS (+85 more)

### Community 27 - "diagram.js"
Cohesion: 0.05
Nodes (46): api, auto(), axesOf(), CAPS, clamp(), cleanName(), Diagram, ease() (+38 more)

### Community 28 - "UUID"
Cohesion: 0.16
Nodes (9): create_schedule_missed_schedule(), create_schedule_travel(), mark_schedule_comment_addressed(), read_schedule_missed_schedules(), read_schedule_performance(), read_schedule_readiness(), read_schedule_travel(), update_existing_schedule() (+1 more)

### Community 29 - "inspect_db_metadata.py"
Cohesion: 0.06
Nodes (45): _approved_query(), _collect_aggregates(), _collect_alembic_version(), _collect_constraints(), _collect_indexes(), _collect_presence(), _collect_tables_and_columns(), _column_present() (+37 more)

### Community 30 - "schedule_service.py"
Cohesion: 0.13
Nodes (9): read_schedules(), complete_engineer_training_workflow(), validate_schedule_readiness_and_mobility(), create_schedule(), delete_schedule(), get_engineer_schedules(), get_schedule_readiness(), get_schedules_paginated() (+1 more)

### Community 31 - "engineer_site_transfer_service.py"
Cohesion: 0.10
Nodes (35): EngineerSiteTransferRequest, approve_transfer_request(), cancel_transfer_request(), create_transfer_request(), get_transfer_request(), list_transfer_requests(), reject_transfer_request(), EngineerSiteTransferRequestCreate (+27 more)

### Community 32 - "users.py"
Cohesion: 0.07
Nodes (32): CompanySettings, get_accessible_companies(), get_me(), login(), logout(), refresh(), check_settings_admin(), get_company_settings_by_id() (+24 more)

### Community 33 - "alembic_fresh_rds/env.py"
Cohesion: 0.07
Nodes (33): _all_script_revisions(), _catalog_inventory(), _fresh_upgrade_steps(), FreshRdsConfigurationError, FreshRdsTarget, load_target_configuration(), _migration_attributes(), _normalize_attnums() (+25 more)

### Community 34 - "User"
Cohesion: 0.08
Nodes (22): complete_engineer_training(), create_engineer(), create_engineer_leave(), create_engineer_schedule(), create_engineer_skill(), create_engineer_visa(), delete_existing_engineer(), get_engineer_photo() (+14 more)

### Community 35 - "get_weekly_review_summary"
Cohesion: 0.06
Nodes (18): get_tier_progression_tasks(), review_tier_progression_task(), get_weekly_review(), ReviewTaskBase, ReviewTaskCreate, ReviewTaskResponse, ReviewTaskReview, MissingFeedbackItem (+10 more)

### Community 36 - "scenes/lib.js"
Cohesion: 0.08
Nodes (49): destroy(), cloudCanvas(), mount(), mount(), mount(), mount(), mount(), mount() (+41 more)

### Community 37 - "photos.mjs"
Cohesion: 0.08
Nodes (42): ALIAS, argv, byId, cmdPath(), CRAFTS, cropFile(), DETAIL_SUBJECTS, download() (+34 more)

### Community 38 - "delete_existing_travel"
Cohesion: 0.13
Nodes (8): delete_existing_travel(), read_travel_arrangements(), update_existing_travel(), create_travel(), delete_travel(), get_engineer_travel(), get_schedule_travel(), update_travel()

### Community 39 - "useSkills.ts"
Cohesion: 0.30
Nodes (13): useCreateSkill(), useDeleteSkill(), useEngineerSkills(), useSkillDetail(), useSkills(), useUpdateSkill(), createSkill(), deleteSkill() (+5 more)

### Community 40 - "test_staging_database_guard.py"
Cohesion: 0.07
Nodes (38): verify_local_staging_database(), download_report(), fix_date_order(), map_engineer_header(), normalize_header(), register_report_ownership(), _report_metadata_path(), swap_month_day() (+30 more)

### Community 41 - "enforce_company_isolation"
Cohesion: 0.04
Nodes (43): create_new_deployment_diary(), delete_existing_deployment_diary(), read_deployment_diaries(), read_single_deployment_diary(), update_existing_deployment_diary(), create_ion_experience(), delete_ion_assessment(), delete_ion_experience() (+35 more)

### Community 42 - "FreshRdsInfrastructureTests"
Cohesion: 0.09
Nodes (3): _CatalogConnection, FreshRdsInfrastructureTests, _load_pure_environment_namespace()

### Community 43 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 44 - "site_access_service.py"
Cohesion: 0.13
Nodes (20): is_client(), is_fab_manager(), is_ops_executive(), is_viewer(), _authorized_admin_for_site(), get_site_capabilities(), grant_site_access(), list_accessible_sites() (+12 more)

### Community 46 - "test_f0_migration.py"
Cohesion: 0.32
Nodes (5): _calls(), _columns(), F0MigrationTests, _literal(), _tree()

### Community 47 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 48 - "useSchedule.ts"
Cohesion: 0.10
Nodes (37): AddPerformanceModalProps, usePerformanceDetail(), useMarkScheduleCommentAddressed(), useScheduleDetail(), useSchedules, useUpdateScheduleCommentStatus(), useTravelDetail(), PaginatedResponse (+29 more)

### Community 50 - "performance_service.py"
Cohesion: 0.09
Nodes (9): read_missed_schedules(), update_existing_missed_schedule(), MissedScheduleCreate, MissedScheduleUpdate, create_missed_schedule(), delete_missed_schedule(), get_engineer_missed_schedules(), get_schedule_missed_schedules() (+1 more)

### Community 51 - "App.tsx"
Cohesion: 0.06
Nodes (70): clsx, framer-motion, lucide-react, react, react-router-dom, tailwind-merge, App(), queryClient (+62 more)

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
Nodes (58): argv, asJson, AUDIENCE, BANNED, BUSY_EDGE, BUSY_RNG, CATEGORY, CHECKS (+50 more)

### Community 68 - "unittest"
Cohesion: 0.27
Nodes (3): B4B073DeletionWorkflowTests, _function_source(), _read()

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
Cohesion: 0.08
Nodes (28): read_company_operational_alerts(), read_engineer_operational_alerts(), read_schedule_operational_alerts(), check_not_engineer(), export_report_csv(), read_category_report(), read_deployments_by_country_report(), read_escalations_report() (+20 more)

### Community 75 - "AST"
Cohesion: 0.25
Nodes (5): _all_field_foreign_keys(), B4B07SourceConsistencyTests, _field_foreign_keys(), _foreign_keys(), _read()

### Community 80 - "test_f0_2_env_compatibility.py"
Cohesion: 0.21
Nodes (3): FreshRdsEnvironmentCompatibilityTests, execute(), _without_execution_entrypoint()

### Community 82 - "_Rows"
Cohesion: 0.12
Nodes (3): _IdentityConnection, _Rows, _sha256()

### Community 85 - "UUID"
Cohesion: 0.21
Nodes (7): get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_expertise(), get_client_geography(), get_client_overview(), get_client_workforce()

### Community 86 - "get_accessible_site_ids"
Cohesion: 0.25
Nodes (7): get_accessible_site_ids(), _FakeDb, _ScalarResult, test_client_and_viewer_are_read_only_company_wide_for_vishay(), test_explicit_access_requires_active_write_row_for_write_scope(), test_manager_gets_all_active_vishay_sites_without_site_rows(), _user()

### Community 87 - "start.mjs"
Cohesion: 0.05
Nodes (45): ALIAS, allTypes, args, axisOrder(), axisVal(), block(), buttonInk(), dealTypes() (+37 more)

### Community 88 - "SiteContext.tsx"
Cohesion: 0.15
Nodes (21): SearchableMultiSelect(), SearchableMultiSelectOption, SearchableMultiSelectProps, isVishayCompany(), SiteContext, SiteContextValue, SiteProvider(), ADMIN_ROLES (+13 more)

### Community 95 - "fx.js"
Cohesion: 0.07
Nodes (45): BASE_UNIFORMS, CALM_SPOTS, clamp(), compose(), cssToHex(), DEFAULT_PALETTE, enforceBudget(), FOCAL (+37 more)

### Community 96 - "copy-lint.mjs"
Cohesion: 0.07
Nodes (47): APART, args, attrOf(), BLOCK, brandsOf(), CAST, CAST_CO, clip() (+39 more)

### Community 103 - "pick.js"
Cohesion: 0.28
Nodes (12): clashes(), dealable(), filterEffects(), fitsKind(), kindOf(), KINDS, parseSlot(), pick() (+4 more)

### Community 104 - "test_phase5g1_remaining_site_isolation.py"
Cohesion: 0.48
Nodes (5): read(), test_admin_restrictions_remain_explicit(), test_engineer_and_schedule_record_guards_cover_remaining_detail_mutations(), test_remaining_list_and_aggregate_layers_use_site_scope(), test_sensitive_router_paths_resolve_authoritative_scope_or_write_guard()

### Community 106 - "ast"
Cohesion: 0.36
Nodes (3): EngineerLevelAlignmentTests, _migration_level_length(), _string_length()

### Community 111 - "UUID"
Cohesion: 0.31
Nodes (8): create_engineer(), _engineer_deletion_blockers(), get_engineer_by_id(), get_engineer_filter_options(), get_engineer_report_data(), get_engineers(), get_engineers_paginated(), update_engineer()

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

### Community 138 - "check_startup_side_effects.py"
Cohesion: 0.31
Nodes (4): main(), _module_level_nodes(), visit(), _terminal_name()

### Community 139 - "motion.js"
Cohesion: 0.19
Nodes (19): boxOf(), counts(), enter(), enterSteps(), fontsIn(), hostOf(), init(), jump() (+11 more)

### Community 140 - "norm"
Cohesion: 0.14
Nodes (19): addressMod, areaMod, basicsMod, CDP, copyChecks(), copyTerms(), holds(), holdsAny() (+11 more)

### Community 141 - "pick"
Cohesion: 0.19
Nodes (13): craftFits(), craftOf(), credit(), die(), NO_TRADE(), norm(), pick(), readHistory() (+5 more)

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

### Community 146 - "create_leave"
Cohesion: 0.23
Nodes (5): create_leave(), delete_leave(), get_engineer_leaves(), get_leaves_paginated(), update_leave()

### Community 147 - "deal.mjs"
Cohesion: 0.15
Nodes (16): args, darkIds(), dealOnce(), draw(), fits(), HAS, here, hero (+8 more)

### Community 148 - "test_vishay_engineer_directory.py"
Cohesion: 0.21
Nodes (5): _CapturingDb, _EmptyResult, _query(), test_company_wide_vishay_directory_includes_unassigned_engineers(), test_site_scoped_vishay_directory_does_not_expand_to_unassigned_engineers()

### Community 149 - "dashboard_service.py"
Cohesion: 0.19
Nodes (9): get_dashboard(), ActionChecklistItem, CountryDistributionItem, DashboardMetricsResponse, DeploymentTrendMonth, KPIStats, RecentActivityItem, StatusDistributionItem (+1 more)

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

### Community 157 - "create_skill"
Cohesion: 0.27
Nodes (4): create_skill(), delete_skill(), get_engineer_skills(), update_skill()

### Community 158 - "layout.js"
Cohesion: 0.37
Nodes (12): collage(), film(), init(), letters(), liveWord(), lockLines(), other(), phone() (+4 more)

### Community 159 - "useLeaves.ts"
Cohesion: 0.40
Nodes (9): useLeaveDetail(), createLeaveRecord(), deleteLeaveRecord(), getEngineerLeaves(), getLeaveById(), getLeaves(), mapApiLeaveToFrontend(), updateLeaveRecord() (+1 more)

### Community 160 - "block"
Cohesion: 0.23
Nodes (13): allow(), applyWaivers(), block(), errorReason(), guard, killTree(), readJson(), readLedger() (+5 more)

### Community 161 - "product-turntable/object.js"
Cohesion: 0.21
Nodes (11): CAM, cross(), dot(), fitCamera(), FORMS, LABELS, NAMES, norm() (+3 more)

### Community 162 - "scripts"
Cohesion: 0.50
Nodes (4): scripts, build, dev, preview

### Community 163 - "staticChecks"
Cohesion: 0.20
Nodes (12): applyFlags(), codeOnly(), fileAt(), findPage(), hashOf(), isUrl(), kindArg(), kitIndex() (+4 more)

### Community 164 - "halftone-screen/effect.js"
Cohesion: 0.38
Nodes (10): clamp(), f1(), fallback(), inks(), layout(), lin(), mount(), params (+2 more)

### Community 165 - "ruled-grounds/effect.js"
Cohesion: 0.38
Nodes (10): clean(), fallback(), geometry(), inBand(), lightAt(), mount(), params, step() (+2 more)

### Community 166 - "update_my_schedule_comments"
Cohesion: 0.22
Nodes (4): ContactUpdatePayload, update_my_contact_info(), update_my_schedule_comments(), update_my_visa_comments()

### Community 167 - "init"
Cohesion: 0.18
Nodes (5): init(), init(), done(), init(), POINTER_SVG

### Community 168 - "browserChecks"
Cohesion: 0.20
Nodes (11): browserChecks(), copyChecks(), errLine(), freshProfile(), inProject(), opt(), parseJson(), profileBase() (+3 more)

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

### Community 176 - "creditsCmd"
Cohesion: 0.39
Nodes (8): creditLine(), creditList(), creditsCmd(), creditSources(), creditsPage(), creditText(), escH(), escRe()

### Community 177 - "_scenes/auto.js"
Cohesion: 0.36
Nodes (7): claimed, IDS, json(), LOOPING, mountAll(), scenes, srcOf()

### Community 178 - "list"
Cohesion: 0.40
Nodes (6): dealable(), isDetailIn(), leadable(), list(), listPlaces(), PD()

### Community 179 - "aurora-curtains/effect.js"
Cohesion: 0.52
Nodes (6): at(), L(), mount(), params, tones(), uniforms()

### Community 180 - "silk-folds/effect.js"
Cohesion: 0.52
Nodes (6): cool(), mount(), params, sheenTurn(), tones(), uniforms()

### Community 182 - "dotOf"
Cohesion: 0.43
Nodes (7): activeIn(), below(), dotOf(), findProject(), lastTouch(), traceFile(), unarmedPage()

### Community 183 - "_print-core/auto.js"
Cohesion: 0.47
Nodes (5): claimed, json(), mountAll(), placeOf(), prints

### Community 184 - "sqlalchemy"
Cohesion: 0.07
Nodes (17): get_safe_database_url(), run_migrations_offline(), run_migrations_online(), downgrade(), upgrade(), upgrade(), upgrade(), upgrade() (+9 more)

### Community 191 - "shaderLint"
Cohesion: 0.50
Nodes (4): glslIn(), isGLSL(), lintGLSL(), shaderLint()

## Knowledge Gaps
- **1 isolated node(s):** `{ color, normalizePalette, readPalette, GLSL_LIB }`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1467 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **75 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `lib()` connect `lib` to `consistency.mjs`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 113 inferred relationships involving `User` (e.g. with `migrate_multitenant()` and `check_main_admin()`) actually correct?**
  _`User` has 113 INFERRED edges - model-reasoned connections that need verification._
- **What connects `{ color, normalizePalette, readPalette, GLSL_LIB }` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `EngineerProfilePage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.09720044792833146 - nodes in this community are weakly interconnected._
- **Why does `User` connect `Engineer` to `visa_service.py`, `company_theme_service.py`, `delete_request_service.py`, `upload.py`, `datetime`, `ion_skill_service.py`, `User`, `client_service.py`, `sites.py`, `get_current_engineer_profile`, `engineer_site_transfer_service.py`, `users.py`, `update_my_schedule_comments`, `test_staging_database_guard.py`, `enforce_company_isolation`, `site_access_service.py`, `TestPaginationAndPerformance`, `sqlalchemy`, `create_my_pto_request`, `delete_my_skill`, `update_my_skill`, `get_company_operational_alerts`, `UUID`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Are the 51 inferred relationships involving `lib()` (e.g. with `arrive()` and `audit()`) actually correct?**
  _`lib()` has 51 INFERRED edges - model-reasoned connections that need verification._
- **Should `ClientPortalPage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.053554040895813046 - nodes in this community are weakly interconnected._