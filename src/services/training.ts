import api from './axios';

export type TrainingStatus = 'NOT_STARTED' | 'SCHEDULED' | 'IN_PROGRESS' | 'COMPLETED' | 'ON_HOLD';
export type TrainingStage = 'PRE_LAPTOP' | 'POST_LAPTOP';
export type AssessmentStatus = 'DRAFT' | 'SUBMITTED' | 'RETURNED' | 'APPROVED';
export type RagClassification = 'GREEN' | 'AMBER' | 'RED';

export const TRAINING_CRITERIA = [
  { key: 'SAFETY', label: 'Safety Score' },
  { key: 'LEARNING_ATTITUDE', label: 'Learning Attitude' },
  { key: 'OWNERSHIP', label: 'Ownership' },
  { key: 'BEHAVIOUR', label: 'Behaviour' },
  { key: 'CONFIDENCE', label: 'Confidence' },
  { key: 'MINDSET', label: 'Mindset' },
  { key: 'COMMUNICATION', label: 'Communication' },
] as const;

export interface TrainingProgram {
  id: string;
  company_id?: string | null;
  name: string;
  description?: string | null;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

export interface TrainingTrainerOption {
  user_id: string;
  full_name: string;
  email?: string | null;
  role: string;
}

export interface TrainingActivityItem {
  id: string;
  source: 'RECORD' | 'SESSION' | 'ASSESSMENT' | string;
  action: string;
  description: string;
  performed_by?: string | null;
  performed_by_name?: string | null;
  reason?: string | null;
  created_at: string;
}

export interface TrainingSession {
  id: string;
  training_record_id: string;
  session_date: string;
  training_stage: TrainingStage;
  topic: string;
  trainer_user_id?: string | null;
  trainer_name?: string | null;
  duration?: string | null;
  remarks?: string | null;
  created_at: string;
}

export interface TrainingRecord {
  id: string;
  company_id: string;
  company_name?: string | null;
  engineer_id: string;
  engineer_name?: string | null;
  orbit_id?: string | null;
  lam_id?: string | null;
  training_program_id?: string | null;
  program_name?: string | null;
  trainer_user_id?: string | null;
  trainer_name?: string | null;
  training_status: TrainingStatus;
  start_date?: string | null;
  completion_date?: string | null;
  laptop_issue_date?: string | null;
  remarks?: string | null;
  sessions_count: number;
  sessions: TrainingSession[];
  created_at: string;
  updated_at: string;
}

export interface AssessmentScoreItem {
  id?: string;
  assessment_id?: string;
  criterion_key: string;
  criterion_label?: string;
  score: number;
}

export interface TrainingAssessmentHistoryItem {
  id: string;
  assessment_id: string;
  action: string;
  previous_values?: Record<string, any> | null;
  new_values?: Record<string, any> | null;
  performed_by?: string | null;
  performed_by_name?: string | null;
  reason?: string | null;
  created_at: string;
}

export interface TrainingAssessment {
  id: string;
  training_record_id: string;
  engineer_id: string;
  engineer_name?: string | null;
  orbit_id?: string | null;
  lam_id?: string | null;
  company_id: string;
  company_name?: string | null;
  assessor_user_id?: string | null;
  assessor_name?: string | null;
  training_status?: TrainingStatus | null;
  training_start_date?: string | null;
  training_completion_date?: string | null;
  laptop_issue_date?: string | null;
  assessment_date: string;
  safety_score?: number | null;
  learning_attitude_score?: number | null;
  ownership_score?: number | null;
  behaviour_score?: number | null;
  confidence_score?: number | null;
  mindset_score?: number | null;
  communication_score?: number | null;
  total_score?: number | null;
  max_score: number;
  rag_classification?: RagClassification | null;
  analysis_by_engineer?: string | null;
  strengths?: string | null;
  improvement_areas?: string | null;
  recommended_actions?: string | null;
  additional_remarks?: string | null;
  assessment_status: AssessmentStatus;
  return_reason?: string | null;
  revision_number: number;
  submitted_at?: string | null;
  approved_by?: string | null;
  approved_by_name?: string | null;
  approved_at?: string | null;
  scores: AssessmentScoreItem[];
  history: TrainingAssessmentHistoryItem[];
  created_at: string;
  updated_at: string;
}

export interface TrainingOverview {
  total_engineers_with_training: number;
  training_in_progress: number;
  training_completed: number;
  assessments_awaiting_review: number;
  assessments_draft: number;
  average_approved_score: number | null;
  green_engineers: number;
  amber_engineers: number;
  red_engineers: number;
  rag_distribution: { GREEN: number; AMBER: number; RED: number };
  recent_activity: TrainingAssessment[];
  pending_reviews: TrainingAssessment[];
  engineers_requiring_improvement: TrainingAssessment[];
}

export interface EngineerTrainingSummary {
  engineer_id: string;
  training_records: TrainingRecord[];
  latest_approved_assessment?: TrainingAssessment | null;
  assessments: TrainingAssessment[];
}

export const getTrainingOverview = async (companyId?: string): Promise<TrainingOverview> => {
  const params = companyId && companyId !== 'all-data' ? { company_id: companyId } : undefined;
  const res = await api.get<TrainingOverview>('/training/overview', { params });
  return res.data;
};

export const getTrainingRecords = async (params?: Record<string, any>) => {
  const res = await api.get<{ items: TrainingRecord[]; page: number; page_size: number; total: number; total_pages: number }>('/training/records', { params });
  return res.data;
};

export const getTrainingRecord = async (id: string): Promise<TrainingRecord> => {
  const res = await api.get<TrainingRecord>(`/training/records/${id}`);
  return res.data;
};

export const createTrainingRecord = async (data: Partial<TrainingRecord>): Promise<TrainingRecord> => {
  const res = await api.post<TrainingRecord>('/training/records', data);
  return res.data;
};

export const createTrainingRecordsBulk = async (data: {
  engineer_ids: string[];
  program_name?: string;
  trainer_name?: string;
  training_status?: TrainingStatus;
  start_date?: string;
  remarks?: string;
}): Promise<TrainingRecord[]> => {
  const res = await api.post<TrainingRecord[]>('/training/records/bulk', data);
  return res.data;
};

export const updateTrainingRecord = async (id: string, data: Partial<TrainingRecord>): Promise<TrainingRecord> => {
  const res = await api.put<TrainingRecord>(`/training/records/${id}`, data);
  return res.data;
};

export const deleteTrainingRecord = async (id: string): Promise<void> => {
  await api.delete(`/training/records/${id}`);
};

export const completeTrainingRecord = async (id: string, data?: { completion_date?: string; remarks?: string }): Promise<TrainingRecord> => {
  const res = await api.post<TrainingRecord>(`/training/records/${id}/complete`, data || {});
  return res.data;
};

export const getTrainingPrograms = async (companyId?: string): Promise<TrainingProgram[]> => {
  const params = companyId && companyId !== 'all-data' ? { company_id: companyId } : undefined;
  const res = await api.get<TrainingProgram[]>('/training/programs', { params });
  return res.data;
};

export const getTrainingTrainers = async (companyId?: string): Promise<TrainingTrainerOption[]> => {
  const params = companyId && companyId !== 'all-data' ? { company_id: companyId } : undefined;
  const res = await api.get<TrainingTrainerOption[]>('/training/trainers', { params });
  return res.data;
};

export const getTrainingRecordActivity = async (recordId: string): Promise<TrainingActivityItem[]> => {
  const res = await api.get<TrainingActivityItem[]>(`/training/records/${recordId}/activity`);
  return res.data;
};

export const addTrainingSession = async (recordId: string, data: Partial<TrainingSession>): Promise<TrainingSession> => {
  const res = await api.post<TrainingSession>(`/training/records/${recordId}/sessions`, data);
  return res.data;
};

export const updateTrainingSession = async (sessionId: string, data: Partial<TrainingSession>): Promise<TrainingSession> => {
  const res = await api.put<TrainingSession>(`/training/sessions/${sessionId}`, data);
  return res.data;
};

export const getTrainingAssessments = async (params?: Record<string, any>) => {
  const res = await api.get<{ items: TrainingAssessment[]; page: number; page_size: number; total: number; total_pages: number }>('/training/assessments', { params });
  return res.data;
};

export const getTrainingAssessment = async (id: string): Promise<TrainingAssessment> => {
  const res = await api.get<TrainingAssessment>(`/training/assessments/${id}`);
  return res.data;
};

export const createTrainingAssessment = async (data: {
  training_record_id: string;
  assessment_date: string;
  safety_score?: number | null;
  learning_attitude_score?: number | null;
  ownership_score?: number | null;
  behaviour_score?: number | null;
  confidence_score?: number | null;
  mindset_score?: number | null;
  communication_score?: number | null;
  scores?: { criterion_key: string; score: number }[];
  analysis_by_engineer?: string;
  strengths?: string;
  improvement_areas?: string;
  recommended_actions?: string;
  additional_remarks?: string;
}): Promise<TrainingAssessment> => {
  const res = await api.post<TrainingAssessment>('/training/assessments', data);
  return res.data;
};

export const updateTrainingAssessment = async (id: string, data: Record<string, any>): Promise<TrainingAssessment> => {
  const res = await api.put<TrainingAssessment>(`/training/assessments/${id}`, data);
  return res.data;
};

export const submitTrainingAssessment = async (id: string): Promise<TrainingAssessment> => {
  const res = await api.post<TrainingAssessment>(`/training/assessments/${id}/submit`);
  return res.data;
};

export const approveTrainingAssessment = async (id: string, reason?: string): Promise<TrainingAssessment> => {
  const res = await api.post<TrainingAssessment>(`/training/assessments/${id}/approve`, { reason });
  return res.data;
};

export const returnTrainingAssessment = async (id: string, reason: string): Promise<TrainingAssessment> => {
  const res = await api.post<TrainingAssessment>(`/training/assessments/${id}/return`, { reason });
  return res.data;
};

export const deleteTrainingAssessment = async (id: string): Promise<void> => {
  await api.delete(`/training/assessments/${id}`);
};

export const getEngineerTrainingSummary = async (engineerId: string): Promise<EngineerTrainingSummary> => {
  const res = await api.get<EngineerTrainingSummary>(`/training/engineers/${engineerId}`);
  return res.data;
};

export const exportTrainingAssessmentsCsv = async (params?: { company_id?: string; assessment_status?: string; rag?: string }) => {
  const res = await api.get('/training/assessments/export/csv', { params, responseType: 'blob' });
  const blob = new Blob([res.data], { type: 'text/csv;charset=utf-8;' });
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = 'shift_training_assessments.csv';
  document.body.appendChild(link);
  link.click();
  link.remove();
  URL.revokeObjectURL(url);
};

