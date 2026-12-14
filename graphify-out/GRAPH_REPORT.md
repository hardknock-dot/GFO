# Graph Report - GFO  (2026-12-14)

## Corpus Check
- 641 files · ~1,360,823 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 100 file(s) not represented in the graph (top: .css 86, (none) 5, .example 3)

## Summary
- 5159 nodes · 16246 edges · 222 communities (142 shown, 80 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 746 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `34b4ea60`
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
- routers/visa.py
- CompanyContext.tsx
- company_theme_service.py
- IonSkillAssessment
- schedules.py
- package.json
- lib
- log_audit
- Engineer
- users.py
- SiteAccessPage.tsx
- useEngineerSelfService.ts
- performance_service.py
- get_current_engineer_profile
- shared.js
- diagram.js
- auth_service.py
- inspect_db_metadata.py
- is_engineer_user
- test_phase5fb_transfer_backend.py
- test_staging_database_guard.py
- alembic_fresh_rds/env.py
- EngineersPage.tsx
- scenes/lib.js
- photos.mjs
- readHtml
- sites.py
- engineer_site_transfer_requests.py
- Header.tsx
- FreshRdsInfrastructureTests
- compilerOptions
- io
- test_f0_migration.py
- compilerOptions
- fontLink
- TestPaginationAndPerformance
- test_f5_1_engineer_level_alignment.py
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
- get_db_health
- AST
- test_f0_2_env_compatibility.py
- _Rows
- database.py
- engineer_service.py
- get_accessible_site_ids
- start.mjs
- unittest
- fx.js
- copy-lint.mjs
- photo.js
- gate.mjs
- bake.mjs
- ref_node_fs
- moments.mjs
- log_audit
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
- soft-light-bars/effect.js
- photoGL
- sleep
- create_deployment_diary
- test_phase5g1_remaining_site_isolation.py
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
- datetime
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
- User
- picture-develops/moment.js
- useSkills.ts
- runSweep
- photo-chapters/moment.js
- chat/fragment.js
- word-highlight/moment.js
- { color, normalizePalette, readPalette, GLSL_LIB }
- shaderLint
- check_startup_side_effects.py
- routers/reports.py
- get_dashboard_metrics
- useLeaves.ts
- pathlib
- f0_core_fresh_schema.py
- 0001_add_engineer_account_fields.py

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
- `run_migrations()` --uses--> `Base`  [INFERRED]
  backend/app/migrate_v2.py → backend/app/database.py
- `test_deployment_diary_flow()` --uses--> `Engineer`  [INFERRED]
  scratch/test_deployment_diary.py → backend/app/models/engineer.py

## Import Cycles
- 2-file cycle: `src/context/CompanyContext.tsx -> src/services/company.ts -> src/context/CompanyContext.tsx`

## Communities (222 total, 80 thin omitted)

### Community 0 - "EngineerProfilePage.tsx"
Cohesion: 0.09
Nodes (84): AddPerformanceModal(), AddPerformanceModalProps, EmptyState(), EngineerPhotoUploadModal(), EngineerPhotoUploadModalProps, GlobalSearch(), GlobalSearchProps, TableSkeleton() (+76 more)

### Community 1 - "Session"
Cohesion: 0.08
Nodes (31): complete_engineer_training(), create_engineer(), create_engineer_leave(), create_engineer_schedule(), create_engineer_skill(), create_engineer_visa(), delete_existing_engineer(), get_engineer_photo() (+23 more)

### Community 2 - "ClientPortalPage.tsx"
Cohesion: 0.05
Nodes (62): ClientCompanyDetailModal(), ClientCompanyDetailModalProps, ClientCompanyShowcase(), ClientCompanyShowcaseProps, ClientDeploymentSection(), ClientDeploymentSectionProps, ClientExpertiseSection(), ClientExpertiseSectionProps (+54 more)

### Community 3 - "UploadPage.tsx"
Cohesion: 0.08
Nodes (29): dependencies, axios@^1.8.2, clsx@^2.1.1, framer-motion@^12.4.10, lucide-react@^0.479.0, react@^18.3.1, react-dom@^18.3.1, react-router-dom@^7.3.0 (+21 more)

### Community 4 - "EngineerIonSkillMatrixTab.tsx"
Cohesion: 0.09
Nodes (59): react-dom, DeleteRequestModal(), DeleteRequestModalProps, EngineerIonSkillMatrixTab(), formatDateShort(), AssessmentDraft, IonAddEditExperienceModal(), IonAddEditExperienceModalProps (+51 more)

### Community 5 - "routers/leave.py"
Cohesion: 0.17
Nodes (8): LeaveCreate, LeaveResponse, LeaveUpdate, create_leave(), delete_leave(), get_engineer_leaves(), get_leaves_paginated(), update_leave()

### Community 6 - "delete_request_service.py"
Cohesion: 0.22
Nodes (17): DeleteRequest, EngineerDeletionRequest, IonSkillAssessment, IonSkillExperience, IonSkillTool, approve_delete_request(), create_delete_request(), get_delete_requests() (+9 more)

### Community 7 - "test_f0_4c_silent_noop.py"
Cohesion: 0.16
Nodes (4): _Connection, FreshRdsSilentNoopTests, _load_pure_environment_namespace(), _Rows

### Community 8 - "engineers.ts"
Cohesion: 0.06
Nodes (64): EngineerIndividualReportViewProps, usePerformanceDetail(), useScheduleDetail(), useUpdateScheduleCommentStatus(), useTravelDetail(), useDeleteVisa(), useExpiringVisas(), useProgressiveVisa() (+56 more)

### Community 9 - "client_service.py"
Cohesion: 0.08
Nodes (41): get_client_companies(), get_client_company_detail(), get_client_deployments(), get_client_expertise(), get_client_geography(), get_client_overview(), get_client_workforce(), ClientAuthorizedCompany (+33 more)

### Community 10 - "typing"
Cohesion: 0.05
Nodes (43): get_db(), EngineerStatusChangeRequest, get_dashboard(), approve_delete_request(), create_delete_request(), list_delete_requests(), reject_delete_request(), approve_deletion_request() (+35 more)

### Community 11 - "upload.py"
Cohesion: 0.09
Nodes (28): BulkUpload, bulk_upload(), clean_val(), get_upload_detail(), get_upload_history(), map_engineer_header(), norm_date(), norm_str() (+20 more)

### Community 12 - "routers/visa.py"
Cohesion: 0.11
Nodes (16): delete_existing_visa(), read_visas(), update_existing_visa(), update_visa_comment_status(), UserOwnerSummary, VisaCommentStatusUpdate, VisaCommentUpdate, VisaCreate (+8 more)

### Community 13 - "CompanyContext.tsx"
Cohesion: 0.06
Nodes (56): COUNTRY_OPTIONS, FAMILIES_BY_PROCESS, FindEngineerMatchDrawer(), FindEngineerMatchDrawerProps, PROCESS_OPTIONS, PRODUCTS_BY_FAMILY, CompanyThemeSection(), CompanyThemeSectionProps (+48 more)

### Community 14 - "company_theme_service.py"
Cohesion: 0.08
Nodes (21): create_company_endpoint(), delete_company_endpoint(), read_companies(), update_company_endpoint(), get_company_theme(), update_company_theme(), CompanyCreate, CompanyResponse (+13 more)

### Community 15 - "IonSkillAssessment"
Cohesion: 0.12
Nodes (21): IonEngineerCurrentSkillItem, IonEngineerSkillSummaryResponse, IonSkillAssessmentCreateItem, IonSkillAssessmentResponse, IonSkillAssessmentUpdateItem, IonSkillExperienceCreate, IonSkillExperienceResponse, IonSkillExperienceUpdate (+13 more)

### Community 16 - "schedules.py"
Cohesion: 0.04
Nodes (37): create_schedule_missed_schedule(), create_schedule_travel(), mark_schedule_comment_addressed(), read_schedule_missed_schedules(), read_schedule_performance(), read_schedule_readiness(), read_schedule_travel(), update_schedule_comment_status() (+29 more)

### Community 17 - "package.json"
Cohesion: 0.09
Nodes (29): allowScripts, esbuild@0.25.12, devDependencies, autoprefixer@^10.4.20, postcss@^8.5.3, tailwindcss@^3.4.17, @types/node@^22.13.10, @types/react@^18.3.18 (+21 more)

### Community 18 - "lib"
Cohesion: 0.06
Nodes (135): lib(), add(), arrive(), audit(), backdrop(), barRoot(), beneath(), bordered() (+127 more)

### Community 19 - "log_audit"
Cohesion: 0.07
Nodes (30): create_user_admin(), get_admin_overview(), get_all_users(), update_user_admin(), get_audit_logs(), batch_provision_and_export_credentials(), generate_temporary_password(), verify_password() (+22 more)

### Community 20 - "Engineer"
Cohesion: 0.10
Nodes (16): Engineer, EngineerMatchItem, EngineerMatchRequest, EngineerMatchResponse, evaluate_engineer_match(), match_engineers(), normalize_country(), resolve_taxonomy() (+8 more)

### Community 21 - "users.py"
Cohesion: 0.13
Nodes (21): get_accessible_companies(), get_me(), login(), logout(), refresh(), check_global_admin(), create_new_user(), delete_user_account() (+13 more)

### Community 22 - "SiteAccessPage.tsx"
Cohesion: 0.09
Nodes (31): SearchableMultiSelect(), SearchableMultiSelectOption, SearchableMultiSelectProps, isVishayCompany(), SiteContext, SiteContextValue, SiteProvider(), useSite() (+23 more)

### Community 23 - "useEngineerSelfService.ts"
Cohesion: 0.17
Nodes (24): useEngineerMe(), useEngineerMeReports(), useEngineerReportSummary(), useUpdateEngineerMeScheduleComments(), getEngineerReportSummary(), createEngineerMeLeave(), createEngineerSkill(), deleteEngineerSkill() (+16 more)

### Community 24 - "performance_service.py"
Cohesion: 0.17
Nodes (8): PerformanceCreate, PerformanceUpdate, create_performance(), delete_performance(), get_engineer_performance(), get_performance_paginated(), get_schedule_performance(), update_performance()

### Community 25 - "get_current_engineer_profile"
Cohesion: 0.06
Nodes (27): ContactUpdatePayload, create_my_pto_request(), create_my_skill(), delete_my_skill(), generate_engineer_report_summary(), get_current_engineer_profile(), get_my_current_schedule(), get_my_leaves() (+19 more)

### Community 26 - "shared.js"
Cohesion: 0.06
Nodes (93): init(), PARAMS, init(), PARAMS, DATA, FULL, init(), MONTHS (+85 more)

### Community 27 - "diagram.js"
Cohesion: 0.05
Nodes (46): api, auto(), axesOf(), CAPS, clamp(), cleanName(), Diagram, ease() (+38 more)

### Community 28 - "auth_service.py"
Cohesion: 0.12
Nodes (25): read_company_operational_alerts(), read_engineer_operational_alerts(), read_schedule_operational_alerts(), update_existing_schedule(), download_report(), OperationalAlert, enforce_engineer_self_service(), enforce_record_site_access() (+17 more)

### Community 29 - "inspect_db_metadata.py"
Cohesion: 0.06
Nodes (45): _approved_query(), _collect_aggregates(), _collect_alembic_version(), _collect_constraints(), _collect_indexes(), _collect_presence(), _collect_tables_and_columns(), _column_present() (+37 more)

### Community 30 - "is_engineer_user"
Cohesion: 0.11
Nodes (13): create_ion_experience(), delete_ion_assessment(), delete_ion_experience(), get_company_ion_skills_summary(), get_engineer_current_skills(), get_engineer_skills_history(), get_single_ion_experience(), list_ion_experiences() (+5 more)

### Community 31 - "test_phase5fb_transfer_backend.py"
Cohesion: 0.12
Nodes (11): EngineerSiteTransferRequestCreate, _CreateDb, _fixture(), _Scalar, test_request_creation_leaves_primary_site_unchanged(), test_request_creation_rejects_duplicate_pending(), test_self_approval_is_rejected(), execute() (+3 more)

### Community 32 - "test_staging_database_guard.py"
Cohesion: 0.08
Nodes (28): verify_local_staging_database(), check_main_admin(), create_user(), export_engineer_credentials(), get_admin_overview(), get_audit_logs(), list_users(), update_user() (+20 more)

### Community 33 - "alembic_fresh_rds/env.py"
Cohesion: 0.07
Nodes (33): _all_script_revisions(), _catalog_inventory(), _fresh_upgrade_steps(), FreshRdsConfigurationError, FreshRdsTarget, load_target_configuration(), _migration_attributes(), _normalize_attnums() (+25 more)

### Community 34 - "EngineersPage.tsx"
Cohesion: 0.16
Nodes (23): EngineerIonSkillMatrixTabProps, useApproveEngineerDeletionRequest(), useEngineerDeletionRequests(), useRejectEngineerDeletionRequest(), useRequestEngineerDeletion(), useCreateEngineer(), useDeleteEngineer(), useUpdateEngineer() (+15 more)

### Community 36 - "scenes/lib.js"
Cohesion: 0.08
Nodes (49): destroy(), cloudCanvas(), mount(), mount(), mount(), mount(), mount(), mount() (+41 more)

### Community 37 - "photos.mjs"
Cohesion: 0.06
Nodes (69): ALIAS, argv, byId, cmdPath(), craftFits(), craftOf(), CRAFTS, credit() (+61 more)

### Community 38 - "readHtml"
Cohesion: 0.27
Nodes (12): attrOf(), brandsOf(), declaredKind(), decode(), hasAttr(), hiddenOrMock(), lint(), readHtml() (+4 more)

### Community 39 - "sites.py"
Cohesion: 0.14
Nodes (23): get_health(), change_site_access(), create_site_access(), list_eligible_site_access_users(), list_my_sites(), list_site_access(), list_site_capabilities(), list_sites() (+15 more)

### Community 40 - "engineer_site_transfer_requests.py"
Cohesion: 0.38
Nodes (7): approve_transfer_request(), cancel_transfer_request(), create_transfer_request(), get_transfer_request(), list_transfer_requests(), reject_transfer_request(), EngineerSiteTransferRequestReview

### Community 41 - "Header.tsx"
Cohesion: 0.19
Nodes (15): HeaderProps, filterAlertsBySettings(), useCompanyOperationalAlerts(), useEngineerOperationalAlerts(), useScheduleOperationalAlerts(), useUpdateCompanySettings(), getCompanyOperationalAlerts(), getEngineerOperationalAlerts() (+7 more)

### Community 42 - "FreshRdsInfrastructureTests"
Cohesion: 0.09
Nodes (3): _CatalogConnection, FreshRdsInfrastructureTests, _load_pure_environment_namespace()

### Community 43 - "compilerOptions"
Cohesion: 0.10
Nodes (19): compilerOptions, allowArbitraryExtensions, allowImportingTsExtensions, erasableSyntaxOnly, jsx, lib, module, moduleDetection (+11 more)

### Community 44 - "io"
Cohesion: 0.14
Nodes (19): AuditLog, create_test_excel_bytes(), create_test_excel_bytes(), get_auth_token(), test_upload_photo_cross_company_rejection(), test_upload_photo_invalid_file_format(), test_upload_photo_oversized_file(), test_upload_photo_sharepoint_failure_rolls_back() (+11 more)

### Community 46 - "test_f0_migration.py"
Cohesion: 0.32
Nodes (5): _calls(), _columns(), F0MigrationTests, _literal(), _tree()

### Community 47 - "compilerOptions"
Cohesion: 0.12
Nodes (16): compilerOptions, allowImportingTsExtensions, erasableSyntaxOnly, lib, module, moduleDetection, noEmit, noFallthroughCasesInSwitch (+8 more)

### Community 48 - "fontLink"
Cohesion: 0.21
Nodes (12): axisOrder(), axisVal(), describe(), fontLink(), isLower(), monoOf(), opt(), pc() (+4 more)

### Community 50 - "test_f5_1_engineer_level_alignment.py"
Cohesion: 0.36
Nodes (3): EngineerLevelAlignmentTests, _migration_level_length(), _string_length()

### Community 51 - "App.tsx"
Cohesion: 0.05
Nodes (85): framer-motion, lucide-react, react, react-router-dom, App(), queryClient, ClientHeaderProps, EmptyStateProps (+77 more)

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
Cohesion: 0.27
Nodes (20): EngineerSiteTransferRequest, EngineerSiteTransferRequestResponse, is_fab_manager(), is_ops_executive(), approve_transfer_request(), cancel_transfer_request(), create_transfer_request(), get_transfer_request() (+12 more)

### Community 67 - "consistency.mjs"
Cohesion: 0.03
Nodes (56): argv, asJson, AUDIENCE, BANNED, BUSY_EDGE, BUSY_RNG, CATEGORY, CHECKS (+48 more)

### Community 68 - "pathlib"
Cohesion: 0.27
Nodes (3): B4B073DeletionWorkflowTests, _function_source(), _read()

### Community 69 - "shader"
Cohesion: 0.06
Nodes (56): mount(), params, tones(), uniforms(), mount(), params, tones(), uniforms() (+48 more)

### Community 70 - "icons.mjs"
Cohesion: 0.08
Nodes (54): ALIAS, argv, CACHE, checkCmd(), clean(), colours(), contentBox(), fetchCached() (+46 more)

### Community 71 - "index.ts"
Cohesion: 0.07
Nodes (47): DeploymentDiarySection(), DeploymentDiarySectionProps, useCreateDeploymentDiary(), useDeleteDeploymentDiary(), useDeploymentDiaries(), useUpdateDeploymentDiary(), useReviewTierProgression(), useTierProgressionTasks() (+39 more)

### Community 72 - "dotted-globe/effect.js"
Cohesion: 0.08
Nodes (55): CITIES, earthSampler(), easeInOut(), easeOut(), fib(), hueIn(), LAKES, LAND (+47 more)

### Community 73 - "build.js"
Cohesion: 0.08
Nodes (50): add(), AXES, axisAngle(), axisOf(), build(), BUILTIN, checkSpec(), colorOf() (+42 more)

### Community 75 - "AST"
Cohesion: 0.25
Nodes (5): _all_field_foreign_keys(), B4B07SourceConsistencyTests, _field_foreign_keys(), _foreign_keys(), _read()

### Community 80 - "test_f0_2_env_compatibility.py"
Cohesion: 0.21
Nodes (3): FreshRdsEnvironmentCompatibilityTests, execute(), _without_execution_entrypoint()

### Community 82 - "_Rows"
Cohesion: 0.12
Nodes (3): _IdentityConnection, _Rows, _sha256()

### Community 84 - "database.py"
Cohesion: 0.11
Nodes (5): global_exception_handler(), read_root(), migrate_multitenant(), run_migrations(), UserCompany

### Community 85 - "engineer_service.py"
Cohesion: 0.07
Nodes (23): ScheduleUpdate, delete_engineer(), _engineer_deletion_blockers(), get_engineer_by_id(), get_engineer_filter_options(), get_engineer_report_data(), get_engineers(), get_engineers_paginated() (+15 more)

### Community 86 - "get_accessible_site_ids"
Cohesion: 0.27
Nodes (6): _FakeDb, _ScalarResult, test_client_and_viewer_are_read_only_company_wide_for_vishay(), test_explicit_access_requires_active_write_row_for_write_scope(), test_manager_gets_all_active_vishay_sites_without_site_rows(), _user()

### Community 87 - "start.mjs"
Cohesion: 0.06
Nodes (33): ALIAS, allTypes, args, block(), buttonInk(), dealTypes(), DEFAULT_MONO, FONT_TAGS() (+25 more)

### Community 95 - "fx.js"
Cohesion: 0.07
Nodes (45): BASE_UNIFORMS, CALM_SPOTS, clamp(), compose(), cssToHex(), DEFAULT_PALETTE, enforceBudget(), FOCAL (+37 more)

### Community 96 - "copy-lint.mjs"
Cohesion: 0.07
Nodes (35): APART, args, BLOCK, CAST, CAST_CO, clip(), COINED, cross (+27 more)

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

### Community 117 - "log_audit"
Cohesion: 0.05
Nodes (31): create_new_deployment_diary(), delete_existing_deployment_diary(), read_deployment_diaries(), read_single_deployment_diary(), update_existing_deployment_diary(), delete_existing_leave(), read_leaves(), update_existing_leave() (+23 more)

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

### Community 146 - "test_phase5g1_remaining_site_isolation.py"
Cohesion: 0.48
Nodes (5): read(), test_admin_restrictions_remain_explicit(), test_engineer_and_schedule_record_guards_cover_remaining_detail_mutations(), test_remaining_list_and_aggregate_layers_use_site_scope(), test_sensitive_router_paths_resolve_authoritative_scope_or_write_guard()

### Community 147 - "deal.mjs"
Cohesion: 0.15
Nodes (16): args, darkIds(), dealOnce(), draw(), fits(), HAS, here, hero (+8 more)

### Community 148 - "validate_vishay_upload_rows"
Cohesion: 0.29
Nodes (8): validate_vishay_upload_rows(), FakeDb, test_cross_company_and_invalid_schedule_references_are_rejected(), test_inactive_site_reference_is_rejected(), test_two_authorized_sites_are_allowed(), test_unauthorized_engineer_and_site_references_are_rejected(), test_valid_single_site_upload_preflight(), workbook_bytes()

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
Cohesion: 0.13
Nodes (10): list_eligible_site_access_users(), list_site_access(), _site_access_scope(), test_client_and_viewer_cannot_inspect_assignments(), test_delete_site_access_removes_assignment(), test_eligible_user_query_requires_active_vishay_association(), test_listing_is_server_scoped_and_returns_assignment_details(), test_site_access_scope_allows_manager_and_explicit_operations_roles() (+2 more)

### Community 160 - "block"
Cohesion: 0.21
Nodes (14): allow(), applyWaivers(), block(), errorReason(), guard, killTree(), readJson(), readLedger() (+6 more)

### Community 161 - "product-turntable/object.js"
Cohesion: 0.21
Nodes (11): CAM, cross(), dot(), fitCamera(), FORMS, LABELS, NAMES, norm() (+3 more)

### Community 163 - "datetime"
Cohesion: 0.12
Nodes (27): upgrade(), upgrade(), upgrade(), upgrade(), upgrade(), Base, CompanySite, CompanyThemeSettings (+19 more)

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
Cohesion: 0.07
Nodes (17): get_tier_progression_tasks(), review_tier_progression_task(), ReviewTaskBase, ReviewTaskCreate, ReviewTaskResponse, ReviewTaskReview, MissingFeedbackItem, OverdueActionItem (+9 more)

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

### Community 184 - "User"
Cohesion: 0.14
Nodes (32): run_migration(), Company, CompanySettings, User, test_engineer_deletion_requests_flow(), get_or_create_company_settings(), update_company_settings(), create_access_token() (+24 more)

### Community 188 - "useSkills.ts"
Cohesion: 0.30
Nodes (13): useCreateSkill(), useDeleteSkill(), useEngineerSkills(), useSkillDetail(), useUpdateSkill(), createSkill(), deleteSkill(), getEngineerSkills() (+5 more)

### Community 191 - "runSweep"
Cohesion: 0.67
Nodes (4): bySev(), clean(), lostFindings(), runSweep()

### Community 212 - "shaderLint"
Cohesion: 0.50
Nodes (4): glslIn(), isGLSL(), lintGLSL(), shaderLint()

### Community 215 - "check_startup_side_effects.py"
Cohesion: 0.31
Nodes (4): main(), _module_level_nodes(), visit(), _terminal_name()

### Community 217 - "routers/reports.py"
Cohesion: 0.13
Nodes (22): check_not_engineer(), export_report_csv(), read_category_report(), read_deployments_by_country_report(), read_escalations_report(), read_feedback_report(), read_reports_summary(), resolve_report_site_scope() (+14 more)

### Community 220 - "get_dashboard_metrics"
Cohesion: 0.32
Nodes (9): ActionChecklistItem, CountryDistributionItem, DashboardMetricsResponse, DeploymentTrendMonth, KPIStats, RecentActivityItem, StatusDistributionItem, get_dashboard_metrics() (+1 more)

### Community 224 - "useLeaves.ts"
Cohesion: 0.31
Nodes (12): useCreateLeave(), useDeleteLeave(), useLeaveDetail(), useUpdateLeave(), createLeaveRecord(), deleteLeaveRecord(), getEngineerLeaves(), getLeaveById() (+4 more)

### Community 225 - "pathlib"
Cohesion: 0.07
Nodes (3): get_safe_database_url(), run_migrations_offline(), run_migrations_online()

## Knowledge Gaps
- **1 isolated node(s):** `{ color, normalizePalette, readPalette, GLSL_LIB }`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1488 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **80 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `lib()` connect `lib` to `consistency.mjs`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Are the 113 inferred relationships involving `User` (e.g. with `migrate_multitenant()` and `check_main_admin()`) actually correct?**
  _`User` has 113 INFERRED edges - model-reasoned connections that need verification._
- **What connects `{ color, normalizePalette, readPalette, GLSL_LIB }` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `EngineerProfilePage.tsx` be split into smaller, more focused modules?**
  _Cohesion score 0.08690575479566305 - nodes in this community are weakly interconnected._
- **Why does `User` connect `User` to `Session`, `delete_request_service.py`, `client_service.py`, `typing`, `upload.py`, `routers/visa.py`, `company_theme_service.py`, `IonSkillAssessment`, `schedules.py`, `log_audit`, `users.py`, `get_current_engineer_profile`, `auth_service.py`, `is_engineer_user`, `test_staging_database_guard.py`, `datetime`, `test_engineer_search_advanced.py`, `sites.py`, `engineer_site_transfer_requests.py`, `io`, `TestPaginationAndPerformance`, `engineer_site_transfer_service.py`, `database.py`, `routers/reports.py`, `log_audit`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Are the 49 inferred relationships involving `Engineer` (e.g. with `request_engineer_deletion()` and `generate_engineer_report_summary()`) actually correct?**
  _`Engineer` has 49 INFERRED edges - model-reasoned connections that need verification._
- **Should `Session` be split into smaller, more focused modules?**
  _Cohesion score 0.07629107981220658 - nodes in this community are weakly interconnected._