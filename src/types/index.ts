export type EngineerStatus = 'Active' | 'Deployed' | 'On Leave' | 'In Transit' | 'Training' | 'Resigned / Terminated' | 'Resigned/Terminated';
export type CompetencyLevel = 'NONE' | 'PM_TECH' | 'SENIOR_ENGINEER' | string;
export type VisaStatus = 'Valid' | 'Expiring Soon' | 'Expired' | 'In Progress' | 'Renewal Pending';
export type TravelStatus = 'Confirmed' | 'Pending Approval' | 'In Transit' | 'Completed' | 'Cancelled';
export type ScheduleStatus = 'Active Assignment' | 'Upcoming' | 'Completed' | 'Standby';
export type UserRole =
  | 'Main Admin'
  | 'Manager'
  | 'Ops Executive'
  | 'Engineer'
  | 'Viewer'
  | 'Global Admin'
  | 'Company Admin'
  | 'Fab Manager'
  | 'Resource Manager'
  | 'Field Engineer'
  | 'Client'
  | 'CLIENT';

export * from './client';

export interface AuditLog {
  audit_id: string;
  user_id: string;
  user_name: string;
  user_email: string;
  user_role: string;
  company_id?: string | null;
  company_name?: string | null;
  action: string;
  entity_type: string;
  entity_id?: string | null;
  description?: string | null;
  old_values?: any;
  new_values?: any;
  ip_address?: string | null;
  created_at: string;
}

export interface GeneralDeleteRequest {
  request_id: string;
  requested_by: string;
  requested_by_name?: string;
  company_id: string;
  company_name?: string;
  entity_type: string;
  entity_id: string;
  entity_name?: string;
  reason: string;
  status: 'PENDING' | 'APPROVED' | 'REJECTED' | 'CANCELLED';
  reviewed_by?: string;
  reviewed_by_name?: string;
  reviewed_at?: string;
  review_comment?: string;
  created_at: string;
}


export type BulkUploadStatus = 'VALIDATING' | 'READY' | 'IMPORTING' | 'COMPLETED' | 'COMPLETED_WITH_ERRORS' | 'FAILED';

export interface BulkUpload {
  uploadId: string;
  companyId: string;
  companyName: string;
  uploadedBy: string;
  uploadedByName: string;
  fileName: string;
  uploadType: string;
  totalRows: number;
  validRows: number;
  errorRows: number;
  duplicateRows: number;
  existingRows: number;
  warningRows: number;
  importedRows: number;
  failedRows: number;
  status: BulkUploadStatus;
  reportFile: string | null;
  createdAt: string;
  completedAt: string | null;
}

export interface Company {
  id: string;
  name: string;
  code: string;
  company_id: string;
  company_name: string;
  short_name: string;
  logo: string;
  is_active?: boolean;
  theme_key?: string;
  tagline: string;
  primaryColor: string;
  primaryHover: string;
  secondaryColor: string;
  accentColor: string;
  accentTransparent: string;
  backgroundColor: string;
  cardColor: string;
  sidebarColor: string;
  sidebarActiveColor: string;
  textColor: string;
  textMutedColor: string;
  textSecondaryAccent?: string;
  textOnPrimary?: string;
  textMainReverse?: string;
  borderColor: string;
}


export interface CompanySummary {
  company_id: string;
  company_name: string;
  short_name?: string;
}

export interface User {
  id: string;
  name: string;
  email: string;
  avatar: string;
  avatar_url?: string;
  goes_by?: string;
  role: UserRole;
  company_name?: string;
  currentCompanyId: string;
  accessibleCompanies: string[];
  companies?: CompanySummary[];
  engineerId?: string;
  engineer_id?: string;
  is_active?: boolean;
  last_login?: string;
}

export interface Engineer {
  id: string;
  orbitId: string;
  customerId: string;
  name: string;
  goesBy?: string;
  email?: string | null;
  phoneNumber?: string | null;
  status: EngineerStatus;
  statusReason?: string;
  resignationReason?: string;
  primaryTool: string;
  moduleType?: string | null;
  level: CompetencyLevel;
  country: string;
  city: string;
  assignedSite?: string;
  yearsExperience?: string | number;
  customerExperience?: string | number;
  industry_experience?: string | null;
  customer_experience?: string | null;
  certificationsCount: number;
  activeProjectsCount: number;
  avatarUrl?: string;
  joinDate: string;
  company_id?: string;
  companyId?: string;
  primarySiteId?: string | null;
  assignedSiteCode?: string | null;
  assignedSiteName?: string | null;
  assignedSiteCountry?: string | null;
  operationalSiteId?: string | null;
  operationalSiteCode?: string | null;
  operationalSiteName?: string | null;
  operationalSiteCountry?: string | null;
  ready_for_primary_role?: boolean;
  readyForPrimaryRole?: boolean;
}

export interface Skill {
  id: string;
  engineerId: string;
  toolModel: string;
  category: 'Etch' | 'Deposition' | 'Clean' | 'Metrology' | 'Ion Implantation' | 'Lithography';
  competencyLevel: CompetencyLevel;
  certified: boolean;
  lastAssessedDate: string;
  certificationAuthority?: string;
  country?: string;
  fab?: string;
  waferSize?: string;
  toolType?: string;
  startDate?: string;
  endDate?: string;
  numberOfTools?: number;
  role?: string;
  previousProcessStartup?: boolean;
  previousCmPm?: boolean;
  readyForPrimaryRole?: boolean;
  comments?: string;
  equipmentManufacturer?: string;
  model?: string;
  process?: string;
  chamber?: string;
  yearsExperience?: number;
  lastTimeOnTool?: string;
  skillLevel?: string;
  preventiveMaintenance?: boolean;
  correctiveMaintenance?: boolean;
  processStartup?: boolean;
  installationExperience?: boolean;
  decommissionExperience?: boolean;
  vendorTrained?: boolean;
  mostRelevantPosition?: string;
  certificationLevel?: string;
}

export interface AssignedEngineerInfo {
  id: string;
  name: string;
  orbitId?: string;
  level?: string;
}

export interface Schedule {
  id: string;
  engineerId: string;
  engineerName: string;
  engineerOrbitId?: string;
  customerName: string;
  siteLocation: string;
  country: string;
  projectCode: string;
  startDate: string;
  endDate: string;
  status: ScheduleStatus;
  shiftType: string;
  supportType?: string;
  fabCity?: string;
  fabSite?: string;
  scheduleStatus?: string;
  remarks?: string;
  commentStatus?: string;
  commentAdressal?: boolean | null;
  ownerId?: string;
  owner_id?: string;
  senior_engineer_id?: string | null;
  senior_engineer_name?: string | null;
  senior_engineer_orbit_id?: string | null;
  senior_engineer_goes_by?: string | null;
  seniorEngineerId?: string | null;
  seniorEngineerName?: string | null;
  seniorEngineerOrbitId?: string | null;
  seniorEngineerGoesBy?: string | null;
  assignedEngineers?: AssignedEngineerInfo[];
  siteId?: string | null;
  waferSize?: number | null;
  travelInsuranceEndDate?: string | null;
}

export interface Travel {
  id: string;
  engineerId: string;
  engineerName: string;
  engineerOrbitId?: string;
  originCountry: string;
  destinationCountry: string;
  departureDate: string;
  returnDate: string;
  visaRequired: boolean;
  status: TravelStatus;
  flightNumber: string;
  hotelBooking: string;
  purpose: string;
  bookingDate?: string;
  travelDate?: string;
  comments?: string;
  scheduleId?: string;
  ownerId?: string;
}

export interface Visa {
  id: string;
  engineerId: string;
  engineerName: string;
  engineerOrbitId?: string;
  country: string;
  visaType: string;
  passportNumber: string;
  issueDate: string;
  expiryDate: string;
  daysUntilExpiry: number;
  status: VisaStatus;
  appliedOn?: string;
  visaStartDate?: string;
  visaEndDate?: string;
  comments?: string;
  commentStatus?: string;
  ownerId?: string;
  owner_id?: string;
  owner?: { id: string; name: string; email: string } | null;
}

export interface EngineerDeletionRequest {
  requestId: string;
  engineerId?: string | null;
  engineerName?: string;
  orbitId?: string;
  requestedBy: string;
  requestedByName?: string;
  companyId: string;
  companyName?: string;
  reason?: string;
  status: 'PENDING' | 'APPROVED' | 'REJECTED';
  reviewedBy?: string;
  reviewedAt?: string;
  reviewComment?: string;
  createdAt?: string;
  updatedAt?: string;
}


export interface EngineerReportSkillSummary {
  category: string;
  tool_type: string;
  number_of_tools: number;
  role: string;
  ready_for_primary_role: boolean;
}

export interface EngineerReportSummary {
  engineer_id: string;
  engineer_name: string;
  upcoming_schedules: number;
  active_skills: number;
  visa_records: number;
  performance_score: string;
  raw_performance_score?: number | null;
  schedules_completed: number;
  next_schedule?: {
    schedule_id?: string | null;
    support_type?: string | null;
    country?: string | null;
    fab_city?: string | null;
    fab_site?: string | null;
    start_date?: string | null;
    end_date?: string | null;
    schedule_status?: string | null;
    remarks?: string | null;
  } | null;
  skills_summary: EngineerReportSkillSummary[];
}


export interface Performance {
  id: string;
  engineerId: string;
  engineerName: string;
  engineerOrbitId?: string;
  rating: number; // 1 - 5
  projectsCompleted: number;
  customerFeedbackScore: number; // percentage e.g. 98
  onTimeArrivalRate: number; // percentage e.g. 99
  reviewDate: string;
  reviewer: string;
  notes: string;
  actualStartDate?: string;
  actualEndDate?: string;
  escalation?: boolean;
  escalationReason?: string;
  feedback?: string;
  score?: number;
  attachment?: string;
  scheduleId?: string;
  ownerId?: string;
}

export interface Leave {


  id: string;
  engineerId: string;
  engineerName: string;
  startDate: string;
  endDate: string;
  type: 'Annual Leave' | 'Sick Leave' | 'Training' | 'Emergency';
  status: 'Approved' | 'Pending' | 'Rejected';
  reason: string;
  leaveType?: string;
  requestedDate?: string;
  requestedOn?: string;
  approvalStatus?: string;
  ownerId?: string;
}

export interface ReportSummary {
  id: string;
  title: string;
  category: 'Engineers' | 'Travel' | 'Visa' | 'Utilization' | 'Performance';
  generatedAt: string;
  generatedBy: string;
  format: 'PDF' | 'CSV' | 'XLSX';
  downloadUrl: string;
}

export interface DistributionMetricData {
  label: string;
  count: number;
  percentage?: number;
}

export interface ReportsSummaryData {
  company_name: string;
  total_engineers: number;
  total_schedules: number;
  upcoming_schedules: number;
  active_schedules: number;
  completed_schedules: number;
  total_skills: number;
  total_visas: number;
  total_leaves: number;
  total_travels: number;
  total_performances: number;
  avg_performance_score?: number | null;
  total_missed_schedules: number;
  total_operational_alerts: number;
  warning_alerts_count: number;
}

export interface CategoryReportData {
  category: string;
  company_name: string;
  total_count: number;
  distributions: Record<string, DistributionMetricData[]>;
  items: Record<string, any>[];
  summary_metrics?: Record<string, any>;
}

export interface UploadCardItem {
  id: string;
  title: string;
  description: string;
  targetEndpoint: string;
  acceptedFormats: string[];
  templateUrl: string;
  lastUploaded?: string;
  lastUploadedBy?: string;
  status: 'Idle' | 'Validating' | 'Success' | 'Error';
}

export interface MissedSchedule {
  id: string;
  engineerId: string;
  engineerName: string;
  engineerOrbitId?: string;
  requestedStartDate: string;
  requestedEndDate: string;
  actualStartDate: string;
  actualEndDate: string;
  reasonForChange: string;
  notesAttachEvidence: string;
  owner: string;
  scheduleId?: string;
  ownerId?: string;
  reason?: string;
  evidence?: string;
  delayReason?: string | null;
  delayResponsible?: 'Engineer' | 'Operations Team' | null;
  delayComment?: string | null;
  delay_reason?: string | null;
  delay_responsible?: 'Engineer' | 'Operations Team' | null;
  delay_comment?: string | null;
}

export interface KPIStats {
  total_engineers: number;
  deployed_engineers: number;
  utilization_rate: number;
  upcoming_travel_count: number;
  expiring_visas_count: number;
  active_projects_count: number;
  distinct_fabs_count?: number;
  engineers_on_fabs_count?: number;
}

export interface DeploymentTrendMonth {
  month: string;
  Deployed: number;
  Active: number;
  OnLeave: number;
}

export interface StatusDistributionItem {
  name: string;
  value: number;
  color: string;
}

export interface CountryDistributionItem {
  name: string;
  value: number;
}

export interface RecentActivityItem {
  id: string;
  name: string;
  avatarUrl?: string;
  assignedSite?: string;
  primaryTool?: string;
  country?: string;
  timeAgo: string;
}

export interface ActionChecklistItem {
  id: string;
  type: string;
  title: string;
  subtitle: string;
  actionText: string;
  targetRoute: string;
}

export interface DashboardMetrics {
  kpi: KPIStats;
  deployment_trend: DeploymentTrendMonth[];
  status_distribution: StatusDistributionItem[];
  country_distribution: CountryDistributionItem[];
  recent_activity: RecentActivityItem[];
  action_checklist: ActionChecklistItem[];
}

export interface DeploymentDiary {
  id: string;
  engineer_id: string;
  company_id: string;
  schedule_id: string | null;
  entry_date: string;
  entry: string;
  created_at: string;
  updated_at: string;
  engineer_name?: string | null;
  fab_site?: string | null;
  fab_city?: string | null;
  country?: string | null;
  support_type?: string | null;
}

export interface DeploymentDiaryCreatePayload {
  entry_date?: string;
  entry: string;
  schedule_id?: string | null;
  engineer_id?: string;
}

export interface DeploymentDiaryUpdatePayload {
  entry_date?: string;
  entry?: string;
  schedule_id?: string | null;
}

export * from './ionSkill';

export interface ReviewTask {
  id: string;
  task_id?: string;
  engineer_id: string;
  engineer_name: string;
  task_type: 'TIER_PROGRESSION' | 'ONBOARDING_READINESS' | 'COMPLIANCE_EXCEPTION' | (string & {});
  status: 'PENDING' | 'APPROVED' | 'REJECTED' | 'DEFERRED' | (string & {});
  current_tier?: string | null;
  target_tier?: string | null;
  proposed_tier?: string | null;
  eligibility_details?: string | null;
  metadata?: {
    criteria_breakdown?: {
      tenure_years?: number;
      required_tenure?: number;
      avg_feedback_score?: number;
      required_feedback?: number;
      certified_skills?: number;
      required_certs?: number;
      completed_schedules?: number;
      required_deployments?: number;
    };
    [key: string]: any;
  } | null;
  reviewer_id?: string | null;
  reviewer_name?: string | null;
  reviewer_notes?: string | null;
  created_at: string;
  reviewed_at?: string | null;
  company_id?: string | null;
}

export interface MissingFeedbackItem {
  schedule_id: string;
  engineer_id: string;
  engineer_name: string;
  customer?: string | null;
  customer_fab?: string | null;
  fab_site?: string | null;
  start_date?: string | null;
  end_date?: string | null;
  days_overdue: number;
}

export interface OverdueActionItem {
  id: string;
  action_type: 'unaddressed_remark' | 'unbooked_travel' | 'expiring_permit' | 'pending_request' | 'SCHEDULE_REMARK_UNADDRESSED' | 'UNBOOKED_TRAVEL' | 'EXPIRING_VISA' | 'PENDING_DELETION' | (string & {});
  priority?: 'P1' | 'P2' | 'P3' | 'P4';
  title: string;
  description: string;
  due_date?: string | null;
  engineer_id?: string;
  engineer_name?: string;
  schedule_id?: string;
  target_route?: string;
  days_overdue: number;
}

export interface WeeklyReviewKPIs {
  compliance_health_score: number;
  missing_feedback_count: number;
  overdue_actions_count: number;
  tier_tasks_count: number;
}

export interface WeeklyReviewResponse {
  week_start: string;
  kpis: WeeklyReviewKPIs;
  missing_feedback: MissingFeedbackItem[];
  overdue_actions: OverdueActionItem[];
  tier_progression_tasks: ReviewTask[];
}

