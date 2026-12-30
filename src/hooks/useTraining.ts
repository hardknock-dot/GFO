import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { useCompany } from '../context/CompanyContext';
import {
  addTrainingSession,
  approveTrainingAssessment,
  completeTrainingRecord,
  createTrainingAssessment,
  createTrainingRecord,
  createTrainingRecordsBulk,
  deleteTrainingAssessment,
  deleteTrainingRecord,
  getEngineerTrainingSummary,
  getTrainingAssessment,
  getTrainingAssessments,
  getTrainingOverview,
  getTrainingPrograms,
  getTrainingRecord,
  getTrainingRecordActivity,
  getTrainingRecords,
  getTrainingTrainers,
  returnTrainingAssessment,
  submitTrainingAssessment,
  updateTrainingAssessment,
  updateTrainingRecord,
  updateTrainingSession,
} from '../services/training';

export const useTrainingOverview = () => {
  const { currentCompany } = useCompany();
  const companyId = currentCompany.id === 'all-data' ? undefined : (currentCompany.company_id || currentCompany.id);
  return useQuery({
    queryKey: ['training-overview', companyId],
    queryFn: () => getTrainingOverview(companyId),
    staleTime: 0,
  });
};

export const useTrainingRecords = (params?: Record<string, any>) => {
  const { currentCompany } = useCompany();
  const companyId = currentCompany.id === 'all-data' ? undefined : (currentCompany.company_id || currentCompany.id);
  const merged = { ...params, company_id: params?.company_id ?? companyId };
  return useQuery({
    queryKey: ['training-records', merged],
    queryFn: () => getTrainingRecords(merged),
    staleTime: 0,
  });
};

export const useTrainingRecord = (id: string) =>
  useQuery({
    queryKey: ['training-record', id],
    queryFn: () => getTrainingRecord(id),
    enabled: !!id,
    staleTime: 0,
  });

export const useTrainingPrograms = (companyId?: string) => {
  const { currentCompany } = useCompany();
  const effectiveCompanyId = companyId ?? (currentCompany.id === 'all-data' ? undefined : (currentCompany.company_id || currentCompany.id));
  return useQuery({
    queryKey: ['training-programs', effectiveCompanyId],
    queryFn: () => getTrainingPrograms(effectiveCompanyId),
    staleTime: 60_000,
  });
};

export const useTrainingTrainers = (companyId?: string) => {
  const { currentCompany } = useCompany();
  const effectiveCompanyId = companyId ?? (currentCompany.id === 'all-data' ? undefined : (currentCompany.company_id || currentCompany.id));
  return useQuery({
    queryKey: ['training-trainers', effectiveCompanyId],
    queryFn: () => getTrainingTrainers(effectiveCompanyId),
    staleTime: 60_000,
  });
};

export const useTrainingRecordActivity = (recordId: string, enabled = true) =>
  useQuery({
    queryKey: ['training-record-activity', recordId],
    queryFn: () => getTrainingRecordActivity(recordId),
    enabled: !!recordId && enabled,
    staleTime: 0,
  });

export const useTrainingAssessments = (params?: Record<string, any>) => {
  const { currentCompany } = useCompany();
  const companyId = currentCompany.id === 'all-data' ? undefined : (currentCompany.company_id || currentCompany.id);
  const merged = { ...params, company_id: params?.company_id ?? companyId };
  return useQuery({
    queryKey: ['training-assessments', merged],
    queryFn: () => getTrainingAssessments(merged),
    staleTime: 0,
  });
};

export const useTrainingAssessment = (id: string) =>
  useQuery({
    queryKey: ['training-assessment', id],
    queryFn: () => getTrainingAssessment(id),
    enabled: !!id,
    staleTime: 0,
  });

export const useEngineerTrainingSummary = (engineerId?: string, enabled = true) =>
  useQuery({
    queryKey: ['engineer-training-summary', engineerId],
    queryFn: () => getEngineerTrainingSummary(engineerId!),
    enabled: !!engineerId && enabled,
    staleTime: 0,
  });

export const useTrainingMutations = () => {
  const qc = useQueryClient();
  const invalidateAll = () => {
    qc.invalidateQueries({ queryKey: ['training-overview'] });
    qc.invalidateQueries({ queryKey: ['training-records'] });
    qc.invalidateQueries({ queryKey: ['training-record'] });
    qc.invalidateQueries({ queryKey: ['training-record-activity'] });
    qc.invalidateQueries({ queryKey: ['training-assessments'] });
    qc.invalidateQueries({ queryKey: ['training-assessment'] });
    qc.invalidateQueries({ queryKey: ['engineer-training-summary'] });
  };

  return {
    createRecord: useMutation({ mutationFn: createTrainingRecord, onSuccess: invalidateAll }),
    createRecordsBulk: useMutation({ mutationFn: createTrainingRecordsBulk, onSuccess: invalidateAll }),
    updateRecord: useMutation({
      mutationFn: ({ id, data }: { id: string; data: any }) => updateTrainingRecord(id, data),
      onSuccess: invalidateAll,
    }),
    completeRecord: useMutation({
      mutationFn: ({ id, data }: { id: string; data?: { completion_date?: string; remarks?: string } }) =>
        completeTrainingRecord(id, data),
      onSuccess: invalidateAll,
    }),
    addSession: useMutation({
      mutationFn: ({ recordId, data }: { recordId: string; data: any }) => addTrainingSession(recordId, data),
      onSuccess: invalidateAll,
    }),
    updateSession: useMutation({
      mutationFn: ({ sessionId, data }: { sessionId: string; data: any }) => updateTrainingSession(sessionId, data),
      onSuccess: invalidateAll,
    }),
    createAssessment: useMutation({ mutationFn: createTrainingAssessment, onSuccess: invalidateAll }),
    updateAssessment: useMutation({
      mutationFn: ({ id, data }: { id: string; data: any }) => updateTrainingAssessment(id, data),
      onSuccess: invalidateAll,
    }),
    submitAssessment: useMutation({ mutationFn: submitTrainingAssessment, onSuccess: invalidateAll }),
    approveAssessment: useMutation({
      mutationFn: ({ id, reason }: { id: string; reason?: string }) => approveTrainingAssessment(id, reason),
      onSuccess: invalidateAll,
    }),
    returnAssessment: useMutation({
      mutationFn: ({ id, reason }: { id: string; reason: string }) => returnTrainingAssessment(id, reason),
      onSuccess: invalidateAll,
    }),
    deleteRecord: useMutation({
      mutationFn: (id: string) => deleteTrainingRecord(id),
      onSuccess: invalidateAll,
    }),
    deleteAssessment: useMutation({
      mutationFn: (id: string) => deleteTrainingAssessment(id),
      onSuccess: invalidateAll,
    }),
  };
};

