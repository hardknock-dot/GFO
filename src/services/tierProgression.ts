import api from './axios';
import type { ReviewTask } from '../types';

export const mapReviewTask = (task: any): ReviewTask => {
  if (!task) return task;
  const id = task.id || task.task_id || '';
  const targetTier = task.target_tier || task.proposed_tier || null;
  return {
    ...task,
    id,
    task_id: task.task_id || id,
    target_tier: targetTier,
    proposed_tier: task.proposed_tier || targetTier,
  };
};

export const isValidUUID = (id?: string | null): boolean => {
  if (!id || typeof id !== 'string') return false;
  const uuidRegex = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
  return uuidRegex.test(id.trim());
};

export const getTierProgressionTasks = async (companyId?: string, status?: string): Promise<ReviewTask[]> => {
  const params: Record<string, string> = {};
  if (companyId && companyId !== 'all-data') params.company_id = companyId;
  if (status) params.status = status;

  const res = await api.get('/tier-progression/tasks', { params });
  return Array.isArray(res.data) ? res.data.map(mapReviewTask) : [];
};

export const reviewTierProgressionTask = async (
  taskId: string,
  action: 'APPROVE' | 'REJECT' | 'DEFER',
  reviewNotes?: string
): Promise<{ success: boolean; message: string; task: ReviewTask }> => {
  if (!taskId || !taskId.trim()) {
    throw new Error('Task ID is required to submit a review decision.');
  }
  if (!isValidUUID(taskId)) {
    throw new Error(`Invalid Task ID: "${taskId}". A valid UUID is required to submit a review decision.`);
  }
  const res = await api.post(`/tier-progression/tasks/${taskId.trim()}/review`, {
    action,
    review_notes: reviewNotes || null,
  });
  return {
    ...res.data,
    task: res.data?.task ? mapReviewTask(res.data.task) : res.data?.task,
  };
};

