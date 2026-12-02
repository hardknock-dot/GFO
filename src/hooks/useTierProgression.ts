import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { getTierProgressionTasks, reviewTierProgressionTask } from '../services/tierProgression';
import { useCompany } from '../context/CompanyContext';

export const useTierProgressionTasks = (statusFilter: string = 'PENDING') => {
  const { currentCompany } = useCompany();
  const companyId = currentCompany.company_id || currentCompany.id;

  return useQuery({
    queryKey: ['tier-progression-tasks', companyId, statusFilter],
    queryFn: () => getTierProgressionTasks(companyId, statusFilter),
    staleTime: 60 * 1000,
  });
};

export const useReviewTierProgression = () => {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: ({
      taskId,
      action,
      reviewNotes,
    }: {
      taskId: string;
      action: 'APPROVE' | 'REJECT' | 'DEFER';
      reviewNotes?: string;
    }) => reviewTierProgressionTask(taskId, action, reviewNotes),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['tier-progression-tasks'] });
      queryClient.invalidateQueries({ queryKey: ['weekly-review'] });
      queryClient.invalidateQueries({ queryKey: ['engineers'] });
    },
  });
};
