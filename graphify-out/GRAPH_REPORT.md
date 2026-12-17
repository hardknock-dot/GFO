# Graph Report - GFO  (2026-12-17)

## Corpus Check
- 654 files · ~1,429,924 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 100 file(s) not represented in the graph (top: .css 86, (none) 5, .example 3)

## Summary
- 5256 nodes · 16505 edges · 231 communities (138 shown, 93 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 750 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `78ddae0b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- EngineerProfilePage.tsx
- auth_service.py
- ClientPortalPage.tsx
- package.json
- EngineerIonSkillMatrixTab.tsx
- UUID
- routers/missed_schedule.py
- test_f0_4c_silent_noop.py
- EngineersPage.tsx
- client_service.py
- delete_requests.py
- upload.py
- engineer_service.py
- CompanyContext.tsx
- pydantic
- ion_skill_service.py
- useAuth
- pydantic
- lib
- fastapi
- services/engineer_matching.py
- users.py
- SiteAccessPage.tsx
- Header.tsx
- object_to_dict
- engineer_me.py
- shared.js
- diagram.js
- deal.mjs
- inspect_db_metadata.py
- sites.py
- is_main_admin
- test_staging_database_guard.py
- alembic_fresh_rds/env.py
- EngineersPage_20261216161456.tsx
- clamp
- scenes/lib.js
- photos.mjs
- enforce_company_isolation
- engineer_deletion_requests.py
- delete_request_service.py
- services/__init__.py
- FreshRdsInfrastructureTests
- compilerOptions
- engineers.ts
- test_f0_migration.py
- compilerOptions
- index.ts
- TestPaginationAndPerformance
- resolve_effective_company_id
- react
- useSkills.ts
- SharePointServiceError
- test_fresh_rds_schema_migrations.py
- .oxlintrc.json
- Settings
- test_phase5fb_transfer_backend.py
- tsconfig.json
- vercel.json
- consistency.mjs
- pathlib
- shader
- icons.mjs
- pick.mjs
- dotted-globe/effect.js
- build.js
- log_audit
- AST
- pick.js
- test_f0_2_env_compatibility.py
- _Rows
- User
- Schedule
- get_accessible_site_ids
- start.mjs
- unittest
- fx.js
- copy-lint.mjs
- make-posters.mjs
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
- motion.js
- norm
- dependencies
- soft-light-bars/effect.js
- photoGL
- sleep
- create_deployment_diary
- test_phase5g1_remaining_site_isolation.py
- company_theme_service.py
- test_vishay_engineer_directory.py
- pathlib
- product-render/auto.js
- withLoop
- get_current_user
- stage
- mountProduct
- bakeDraw
- line-engraving/effect.js
- test_vishay_schedule_workflow.py
- layout.js
- useLeaves.ts
- block
- product-turntable/object.js
- User
- halftone-screen/effect.js
- ruled-grounds/effect.js
- init
- gradient-mesh/effect.js
- s
- painterly-landscape/effect.js
- get_tier_progression_tasks
- film-light-leak/effect.js
- god-rays/effect.js
- prism-dispersion/effect.js
- _scenes/auto.js
- engineers.py
- aurora-curtains/effect.js
- silk-folds/effect.js
- print-globe/object.js
- _print-core/auto.js
- picture-develops/moment.js
- photo-chapters/moment.js
- chat/fragment.js
- word-highlight/moment.js
- { color, normalizePalette, readPalette, GLSL_LIB }
- travel_service.py
- routers/reports.py
- alembic/env.py
- read_root

## God Nodes (most connected - your core abstractions)
1. `User` - 219 edges
2. `Engineer` - 154 edges
3. `lib()` - 148 edges
4. `Company` - 126 edges
5. `enforce_company_isolation()` - 99 edges
6. `react` - 95 edges
7. `useCompany()` - 94 edges
8. `useAuth()` - 84 edges
9. `Schedule` - 83 edges
10. `lucide-react` - 77 edges

## Surprising Connections (you probably didn't know these)
- `test_deployment_diary_flow()` --uses--> `Company`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/company.py
- `test_deployment_diary_flow()` --uses--> `Engineer`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/engineer.py
- `test_company_theme_api()` --uses--> `User`  [INFERRED]
  scratch/test_company_theme.py → backend/app/models/user.py
- `test_api_endpoints()` --uses--> `User`  [INFERRED]
  scratch/test_deployment_diary_api.py → backend/app/models/user.py
- `test_deployment_diary_flow()` --uses--> `DeploymentDiaryCreate`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/schemas/deployment_diary.py

## Import Cycles
- 2-file cycle: `src/context/CompanyContext.tsx -> src/services/company.ts -> src/context/CompanyContext.tsx`

## Communities (231 total, 93 thin omitted)

### Community 0 - "EngineerProfilePage.tsx"
Cohesion: 0.08
Nodes (67): AddPerformanceModal(), AddPerformanceModalProps, EngineerPhotoUploadModal(), EngineerPhotoUploadModalProps, DeploymentDiarySectionProps, DatePicker, Modal(), ModalProps (+59 more)

### Community 1 - "auth_service.py"
Cohesion: 0.10
Nodes (44): UserSiteAccess, get_company_theme(), get_dashboard(), read_engineer_schedules(), read_schedules(), update_existing_schedule(), require_manager_or_admin(), download_report() (+36 more)

### Community 2 - "ClientPortalPage.tsx"
Cohesion: 0.05
Nodes (61): ClientCompanyDetailModal(), ClientCompanyDetailModalProps, ClientCompanyShowcase(), ClientCompanyShowcaseProps, ClientDeploymentSection(), ClientDeploymentSectionProps, ClientExpertiseSection(), ClientExpertiseSectionProps (+53 more)

### Community 3 - "package.json"
Cohesion: 0.09
Nodes (29): allowScripts, esbuild@0.25.12, devDependencies, autoprefixer@^10.4.20, postcss@^8.5.3, tailwindcss@^3.4.17, @types/node@^22.13.10, @types/react@^18.3.18 (+21 more)

### Community 4 - "EngineerIonSkillMatrixTab.tsx"
Cohesion: 0.09
Nodes (59): react-dom, DeleteRequestModal(), DeleteRequestModalProps, EngineerIonSkillMatrixTab(), EngineerIonSkillMatrixTabProps, formatDateShort(), AssessmentDraft, IonAddEditExperienceModal() (+51 more)

### Community 5 - "UUID"
Cohesion: 0.14
Nodes (10): create_schedule_missed_schedule(), create_schedule_performance(), delete_existing_schedule(), mark_schedule_comment_addressed(), read_schedule_missed_schedules(), read_schedule_performance(), read_schedule_readiness(), read_schedule_travel() (+2 more)

### Community 6 - "routers/missed_schedule.py"
Cohesion: 0.10
Nodes (13): delete_existing_missed_schedule(), read_missed_schedules(), update_existing_missed_schedule(), MissedScheduleCreate, MissedScheduleResponse, MissedScheduleUpdate, apply_vishay_schedule_site_scope(), create_missed_schedule() (+5 more)

### Community 7 - "test_f0_4c_silent_noop.py"
Cohesion: 0.16
Nodes (4): _Connection, FreshRdsSilentNoopTests, _load_pure_environment_namespace(), _Rows

### Community 8 - "EngineersPage.tsx"
Cohesion: 0.09
Nodes (44): COUNTRY_OPTIONS, FAMILIES_BY_PROCESS, FindEngineerMatchDrawer(), FindEngineerMatchDrawerProps, PROCESS_OPTIONS, PRODUCTS_BY_FAMILY, getCompanyTheme(), presetToCompanyTheme() (+36 more)

### Community 9 - "client_service.py"
Cohesion: 0.08
Nodes (41): get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_expertise(), get_client_geography(), get_client_overview(), get_client_workforce(), ClientAuthorizedCompany (+33 more)

### Community 10 - "delete_requests.py"
Cohesion: 0.20
Nodes (8): approve_delete_request(), create_delete_request(), list_delete_requests(), reject_delete_request(), DeleteRequestCreate, DeleteRequestResponse, Config, DeleteRequestReview

### Community 11 - "upload.py"
Cohesion: 0.12
Nodes (23): BulkUpload, bulk_upload(), clean_val(), get_upload_detail(), get_upload_history(), map_engineer_header(), norm_date(), norm_str() (+15 more)

### Community 12 - "engineer_service.py"
Cohesion: 0.18
Nodes (10): UserOwnerSummary, VisaCommentUpdate, VisaCreate, VisaUpdate, create_visa(), delete_visa(), get_engineer_visa(), get_visa_paginated() (+2 more)

### Community 13 - "CompanyContext.tsx"
Cohesion: 0.05
Nodes (64): EngineerIndividualReportViewProps, CompanyThemeSection(), CompanyThemeSectionProps, applyEngineerTheme(), applyThemePreset(), AXCELIS_CCS_THEME, AXCELIS_THEME, COMPANY_IDENTIFIER_THEME_MAP (+56 more)

### Community 14 - "pydantic"
Cohesion: 0.12
Nodes (15): create_company_endpoint(), delete_company_endpoint(), read_companies(), update_company_endpoint(), CompanyCreate, CompanyResponse, CompanyUpdate, create_company() (+7 more)

### Community 15 - "ion_skill_service.py"
Cohesion: 0.12
Nodes (21): IonEngineerCurrentSkillItem, IonEngineerSkillSummaryResponse, IonSkillAssessmentCreateItem, IonSkillAssessmentResponse, IonSkillAssessmentUpdateItem, IonSkillExperienceCreate, IonSkillExperienceResponse, IonSkillExperienceUpdate (+13 more)

### Community 16 - "useAuth"
Cohesion: 0.07
Nodes (64): ErrorState(), ErrorStateProps, CardSkeleton(), LoadingSkeletonProps, NotificationToastContainer(), DeploymentDiarySection(), ScheduleCommentsCard(), ScheduleCommentsCardProps (+56 more)

### Community 17 - "pydantic"
Cohesion: 0.11
Nodes (14): DeploymentDiaryCreate, DeploymentDiaryResponse, DeploymentDiaryUpdate, PTOResponse, ReviewTaskBase, ReviewTaskCreate, ReviewTaskResponse, ReviewTaskReview (+6 more)

### Community 18 - "lib"
Cohesion: 0.06
Nodes (135): lib(), add(), arrive(), audit(), backdrop(), barRoot(), beneath(), bordered() (+127 more)

### Community 19 - "fastapi"
Cohesion: 0.05
Nodes (41): get_db(), migrate_multitenant(), UserCompany, check_main_admin(), create_user(), export_engineer_credentials(), get_admin_overview(), get_audit_logs() (+33 more)

### Community 20 - "services/engineer_matching.py"
Cohesion: 0.15
Nodes (14): EngineerMatchItem, EngineerMatchRequest, EngineerMatchResponse, evaluate_engineer_match(), match_engineers(), normalize_country(), resolve_taxonomy(), test_match_engineers_service_tenant_isolation_and_overlap() (+6 more)

### Community 21 - "users.py"
Cohesion: 0.11
Nodes (20): get_accessible_companies(), get_me(), login(), logout(), check_global_admin(), create_new_user(), delete_user_account(), get_all_users() (+12 more)

### Community 22 - "SiteAccessPage.tsx"
Cohesion: 0.15
Nodes (21): SearchableMultiSelect(), SearchableMultiSelectOption, SearchableMultiSelectProps, isVishayCompany(), SiteContext, SiteContextValue, SiteProvider(), ADMIN_ROLES (+13 more)

### Community 23 - "Header.tsx"
Cohesion: 0.12
Nodes (25): AppLayout(), Header(), HeaderProps, Sidebar(), SidebarProps, useCompany(), filterAlertsBySettings(), useCompanyOperationalAlerts() (+17 more)

### Community 24 - "object_to_dict"
Cohesion: 0.10
Nodes (15): create_new_performance(), delete_existing_performance(), read_performances(), update_existing_performance(), PerformanceCreate, PerformanceUpdate, object_to_dict(), sanitize_values() (+7 more)

### Community 25 - "engineer_me.py"
Cohesion: 0.05
Nodes (35): VishaySkillMatrix, ContactUpdatePayload, create_my_pto_request(), create_my_skill(), delete_my_skill(), generate_engineer_report_summary(), get_current_engineer_profile(), get_my_current_schedule() (+27 more)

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

### Community 30 - "sites.py"
Cohesion: 0.10
Nodes (23): update_company_theme(), get_db_health(), get_health(), change_site_access(), create_site_access(), list_eligible_site_access_users(), list_my_sites(), list_site_access() (+15 more)

### Community 31 - "is_main_admin"
Cohesion: 0.18
Nodes (13): EngineerStatusChangeRequest, approve_status_change_request(), list_engineer_status_change_requests(), reject_status_change_request(), request_engineer_status_change(), EngineerStatusChangeRequestCreate, EngineerStatusChangeRequestResponse, EngineerStatusChangeRequestReview (+5 more)

### Community 32 - "test_staging_database_guard.py"
Cohesion: 0.05
Nodes (42): verify_local_staging_database(), fix_date_order(), register_report_ownership(), _report_metadata_path(), swap_month_day(), validate_vishay_upload_rows(), test_both_swapped(), test_end_swapped_start_unswapped() (+34 more)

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

### Community 38 - "enforce_company_isolation"
Cohesion: 0.05
Nodes (25): create_new_deployment_diary(), delete_existing_deployment_diary(), read_deployment_diaries(), read_single_deployment_diary(), update_existing_deployment_diary(), create_ion_experience(), delete_ion_assessment(), delete_ion_experience() (+17 more)

### Community 39 - "engineer_deletion_requests.py"
Cohesion: 0.22
Nodes (6): approve_deletion_request(), list_engineer_deletion_requests(), reject_deletion_request(), request_engineer_deletion(), EngineerDeletionRequestCreate, EngineerDeletionRequestReview

### Community 40 - "delete_request_service.py"
Cohesion: 0.20
Nodes (20): DeleteRequest, EngineerDeletionRequest, IonSkillAssessment, IonSkillExperience, IonSkillTool, EngineerDeletionRequestResponse, approve_delete_request(), create_delete_request() (+12 more)

### Community 41 - "services/__init__.py"
Cohesion: 0.15
Nodes (6): delete_existing_leave(), read_leaves(), update_existing_leave(), LeaveResponse, LeaveUpdate, update_leave()

### Community 42 - "FreshRdsInfrastructureTests"
Cohesion: 0.08
Nodes (3): _CatalogConnection, FreshRdsInfrastructureTests, _load_pure_environment_namespace()

### Community 43 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 44 - "engineers.ts"
Cohesion: 0.08
Nodes (49): useCreateMissedSchedule(), useDeleteMissedSchedule(), useUpdateMissedSchedule(), usePerformanceDetail(), useTravelDetail(), useExpiringVisas(), useProgressiveVisa(), useRenewVisa() (+41 more)

### Community 46 - "test_f0_migration.py"
Cohesion: 0.32
Nodes (5): _calls(), _columns(), F0MigrationTests, _literal(), _tree()

### Community 47 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 48 - "index.ts"
Cohesion: 0.05
Nodes (57): @tanstack/react-query, getPathBounds(), WorldMapDistribution(), WorldMapDistributionProps, FileUpload(), useDashboard(), useCategoryReport(), useReportsSummary() (+49 more)

### Community 50 - "resolve_effective_company_id"
Cohesion: 0.10
Nodes (18): CompanySettings, check_settings_admin(), get_company_settings_by_id(), get_current_user_company_settings(), resolve_effective_company_id(), update_settings(), CompanySettingsResponse, CompanySettingsUpdateRequest (+10 more)

### Community 51 - "react"
Cohesion: 0.07
Nodes (69): clsx, framer-motion, lucide-react, react, react-router-dom, tailwind-merge, App(), queryClient (+61 more)

### Community 53 - "useSkills.ts"
Cohesion: 0.30
Nodes (13): useCreateSkill(), useDeleteSkill(), useEngineerSkills(), useSkillDetail(), useUpdateSkill(), createSkill(), deleteSkill(), getEngineerSkills() (+5 more)

### Community 56 - "test_fresh_rds_schema_migrations.py"
Cohesion: 0.33
Nodes (5): _calls(), _columns_and_fks(), _files_by_tree(), FreshRdsSchemaMigrationTests, _literal()

### Community 58 - ".oxlintrc.json"
Cohesion: 0.33
Nodes (5): plugins, rules, react/only-export-components, react/rules-of-hooks, $schema

### Community 61 - "test_phase5fb_transfer_backend.py"
Cohesion: 0.11
Nodes (18): approve_transfer_request(), cancel_transfer_request(), create_transfer_request(), get_transfer_request(), list_transfer_requests(), reject_transfer_request(), EngineerSiteTransferRequestCreate, EngineerSiteTransferRequestReview (+10 more)

### Community 67 - "consistency.mjs"
Cohesion: 0.03
Nodes (62): argv, asJson, AUDIENCE, BANNED, BUSY_EDGE, BUSY_RNG, CATEGORY, CHECKS (+54 more)

### Community 68 - "pathlib"
Cohesion: 0.31
Nodes (3): B4B073DeletionWorkflowTests, _function_source(), _read()

### Community 69 - "shader"
Cohesion: 0.06
Nodes (56): mount(), params, tones(), uniforms(), mount(), params, tones(), uniforms() (+48 more)

### Community 70 - "icons.mjs"
Cohesion: 0.08
Nodes (53): ALIAS, argv, CACHE, checkCmd(), clean(), colours(), contentBox(), fetchCached() (+45 more)

### Community 71 - "pick.mjs"
Cohesion: 0.19
Nodes (11): DARK, deal(), FLAT_TYPES, HERE, OWN_LOUD, random(), roleOf(), strHash() (+3 more)

### Community 72 - "dotted-globe/effect.js"
Cohesion: 0.08
Nodes (55): CITIES, earthSampler(), easeInOut(), easeOut(), fib(), hueIn(), LAKES, LAND (+47 more)

### Community 73 - "build.js"
Cohesion: 0.08
Nodes (50): add(), AXES, axisAngle(), axisOf(), build(), BUILTIN, checkSpec(), colorOf() (+42 more)

### Community 74 - "log_audit"
Cohesion: 0.23
Nodes (21): EngineerSiteTransferRequest, EngineerSiteTransferRequestResponse, log_audit(), create_engineer(), get_engineer_by_id(), get_engineers(), update_engineer(), approve_transfer_request() (+13 more)

### Community 75 - "AST"
Cohesion: 0.15
Nodes (8): _all_field_foreign_keys(), B4B07SourceConsistencyTests, _field_foreign_keys(), _foreign_keys(), _read(), EngineerLevelAlignmentTests, _migration_level_length(), _string_length()

### Community 78 - "pick.js"
Cohesion: 0.28
Nodes (12): clashes(), dealable(), filterEffects(), fitsKind(), kindOf(), KINDS, parseSlot(), pick() (+4 more)

### Community 80 - "test_f0_2_env_compatibility.py"
Cohesion: 0.21
Nodes (3): FreshRdsEnvironmentCompatibilityTests, execute(), _without_execution_entrypoint()

### Community 82 - "_Rows"
Cohesion: 0.12
Nodes (3): _IdentityConnection, _Rows, _sha256()

### Community 84 - "User"
Cohesion: 0.09
Nodes (26): downgrade(), upgrade(), upgrade(), upgrade(), upgrade(), upgrade(), upgrade(), downgrade() (+18 more)

### Community 85 - "Schedule"
Cohesion: 0.08
Nodes (18): Schedule, AssignedEngineerSummary, ScheduleCreate, ScheduleMarkAddressedResponse, ScheduleUpdate, get_engineer_filter_options(), get_engineer_report_data(), get_engineers_paginated() (+10 more)

### Community 86 - "get_accessible_site_ids"
Cohesion: 0.27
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

### Community 98 - "make-posters.mjs"
Cohesion: 0.10
Nodes (15): args, child, guard, here, kill(), MIME, opt(), portFile (+7 more)

### Community 112 - "photo.js"
Cohesion: 0.06
Nodes (43): FLAT, inks(), mount(), params, analyse(), analyses, BASE, bestSrc() (+35 more)

### Community 113 - "gate.mjs"
Cohesion: 0.04
Nodes (70): applyFlags(), args, attrs(), base, browserChecks(), children, codeOnly(), copyChecks() (+62 more)

### Community 114 - "bake.mjs"
Cohesion: 0.07
Nodes (38): addRing(), area(), args, bb, BOX, chains(), clipLine(), clipRing() (+30 more)

### Community 115 - "ref_node_fs"
Cohesion: 0.09
Nodes (15): files, here, glslProblems(), files, here, MUST_CATCH, MUST_PASS, OBJECTS (+7 more)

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
Cohesion: 0.09
Nodes (35): args, buildIndex(), CDP, checkFilters(), commands, die(), ENUMS, findChrome() (+27 more)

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
Cohesion: 0.15
Nodes (18): addressMod, areaMod, basicsMod, CDP, copyChecks(), copyTerms(), holds(), holdsAny() (+10 more)

### Community 141 - "dependencies"
Cohesion: 0.15
Nodes (13): dependencies, axios@^1.8.2, clsx@^2.1.1, framer-motion@^12.4.10, lucide-react@^0.479.0, react@^18.3.1, react-dom@^18.3.1, react-router-dom@^7.3.0 (+5 more)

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

### Community 147 - "company_theme_service.py"
Cohesion: 0.29
Nodes (5): CompanyThemeSettings, CompanyThemeResponse, Config, CompanyThemeUpdate, build_company_theme_response()

### Community 148 - "test_vishay_engineer_directory.py"
Cohesion: 0.23
Nodes (5): _CapturingDb, _EmptyResult, _query(), test_company_wide_vishay_directory_includes_unassigned_engineers(), test_site_scoped_vishay_directory_does_not_expand_to_unassigned_engineers()

### Community 149 - "pathlib"
Cohesion: 0.11
Nodes (8): read(), test_backend_uses_exact_shift_values_and_default(), test_frontend_serializes_and_displays_shift_type(), read(), test_directory_sends_assigned_fab_and_supports_unassigned_filter(), test_engineer_schema_reuses_primary_site_id(), test_non_vishay_creation_path_remains_conditional(), test_vishay_creation_requires_server_validated_site()

### Community 150 - "product-render/auto.js"
Cohesion: 0.19
Nodes (15): apply(), ATTRS, cache, claimed, json(), mountAll(), optsOf(), placeOf() (+7 more)

### Community 151 - "withLoop"
Cohesion: 0.20
Nodes (10): init(), init(), DATA, init(), PREV, isStill(), withLoop(), init() (+2 more)

### Community 152 - "get_current_user"
Cohesion: 0.29
Nodes (5): delete_existing_visa(), read_visas(), update_existing_visa(), update_visa_comment_status(), VisaCommentStatusUpdate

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

### Community 159 - "useLeaves.ts"
Cohesion: 0.36
Nodes (10): useDeleteLeave(), useLeaveDetail(), createLeaveRecord(), deleteLeaveRecord(), getEngineerLeaves(), getLeaveById(), getLeaves(), mapApiLeaveToFrontend() (+2 more)

### Community 160 - "block"
Cohesion: 0.15
Nodes (20): activeIn(), allow(), applyWaivers(), below(), block(), dotOf(), errorReason(), findProject() (+12 more)

### Community 161 - "product-turntable/object.js"
Cohesion: 0.21
Nodes (11): CAM, cross(), dot(), fitCamera(), FORMS, LABELS, NAMES, norm() (+3 more)

### Community 163 - "User"
Cohesion: 0.09
Nodes (52): global_exception_handler(), run_migration(), AuditLog, Company, Engineer, User, refresh(), test_engineer_deletion_requests_flow() (+44 more)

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

### Community 177 - "_scenes/auto.js"
Cohesion: 0.36
Nodes (7): claimed, IDS, json(), LOOPING, mountAll(), scenes, srcOf()

### Community 178 - "engineers.py"
Cohesion: 0.10
Nodes (29): complete_engineer_training(), create_engineer(), create_engineer_leave(), create_engineer_schedule(), create_engineer_skill(), create_engineer_visa(), delete_existing_engineer(), get_engineer_photo() (+21 more)

### Community 179 - "aurora-curtains/effect.js"
Cohesion: 0.52
Nodes (6): at(), L(), mount(), params, tones(), uniforms()

### Community 180 - "silk-folds/effect.js"
Cohesion: 0.52
Nodes (6): cool(), mount(), params, sheenTurn(), tones(), uniforms()

### Community 183 - "_print-core/auto.js"
Cohesion: 0.47
Nodes (5): claimed, json(), mountAll(), placeOf(), prints

### Community 212 - "travel_service.py"
Cohesion: 0.11
Nodes (13): create_schedule_travel(), delete_existing_travel(), read_travel_arrangements(), update_existing_travel(), TravelCreate, TravelResponse, TravelUpdate, create_travel() (+5 more)

### Community 217 - "routers/reports.py"
Cohesion: 0.07
Nodes (35): read_company_operational_alerts(), read_engineer_operational_alerts(), read_schedule_operational_alerts(), check_not_engineer(), export_report_csv(), read_category_report(), read_deployments_by_country_report(), read_escalations_report() (+27 more)

### Community 237 - "alembic/env.py"
Cohesion: 0.47
Nodes (3): get_safe_database_url(), run_migrations_offline(), run_migrations_online()

## Knowledge Gaps
- **1 isolated node(s):** `{ color, normalizePalette, readPalette, GLSL_LIB }`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1529 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **93 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `lib()` connect `lib` to `consistency.mjs`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **Are the 113 inferred relationships involving `User` (e.g. with `migrate_multitenant()` and `check_main_admin()`) actually correct?**
  _`User` has 113 INFERRED edges - model-reasoned connections that need verification._
- **What connects `{ color, normalizePalette, readPalette, GLSL_LIB }` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `EngineerProfilePage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.08424908424908426 - nodes in this community are weakly interconnected._
- **Why does `User` connect `User` to `auth_service.py`, `routers/missed_schedule.py`, `client_service.py`, `delete_requests.py`, `upload.py`, `engineer_service.py`, `pydantic`, `ion_skill_service.py`, `fastapi`, `company_theme_service.py`, `users.py`, `object_to_dict`, `engineer_me.py`, `get_current_user`, `sites.py`, `is_main_admin`, `test_staging_database_guard.py`, `enforce_company_isolation`, `engineer_deletion_requests.py`, `delete_request_service.py`, `services/__init__.py`, `TestPaginationAndPerformance`, `engineers.py`, `resolve_effective_company_id`, `test_phase5fb_transfer_backend.py`, `log_audit`, `User`, `travel_service.py`, `routers/reports.py`, `test_engineer_search_advanced.py`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **Are the 41 inferred relationships involving `Engineer` (e.g. with `request_engineer_deletion()` and `generate_engineer_report_summary()`) actually correct?**
  _`Engineer` has 41 INFERRED edges - model-reasoned connections that need verification._
- **Should `auth_service.py` be split into smaller, more focused modules?**
  _Cohesion score 0.09820031298904539 - nodes in this community are weakly interconnected._