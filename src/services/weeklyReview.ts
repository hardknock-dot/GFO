import api from './axios';
import type { WeeklyReviewResponse, MissingFeedbackItem } from '../types';

import { mapReviewTask } from './tierProgression';

export { mapReviewTask };

export const mapMissingFeedback = (item: any): MissingFeedbackItem => {
  if (!item) return item;
  const customerName = item.customer || item.customer_fab || item.fab_site || null;
  return {
    ...item,
    customer: customerName,
    customer_fab: customerName,
    fab_site: item.fab_site || customerName,
    start_date: item.start_date || null,
    end_date: item.end_date || null,
  };
};

export const getWeeklyReview = async (weekStart?: string, companyId?: string): Promise<WeeklyReviewResponse> => {
  const params: Record<string, string> = {};
  if (weekStart) params.week_start = weekStart;
  if (companyId && companyId !== 'all-data') params.company_id = companyId;

  const res = await api.get('/weekly-review', { params });
  const data = res.data;
  if (data) {
    if (Array.isArray(data.tier_progression_tasks)) {
      data.tier_progression_tasks = data.tier_progression_tasks.map(mapReviewTask);
    }
    if (Array.isArray(data.missing_feedback)) {
      data.missing_feedback = data.missing_feedback.map(mapMissingFeedback);
    }
  }
  return data;
};
