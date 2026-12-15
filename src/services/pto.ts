import api from './axios';

export interface PTORecord {
  id: string;
  pto_id: string;
  schedule_id: string;
  engineer_id: string;
  engineer_name: string;
  employee_id?: string | null;
  company_id: string;
  company_name?: string | null;
  site_id?: string | null;
  site_code?: string | null;
  site_name?: string | null;
  deployment_end_date: string;
  pto_start_date: string;
  pto_completion_date: string;
  remaining_days: number;
  status: 'ACTIVE' | 'COMPLETED';
  alert?: string | null;
}

export const getPtoRecords = async (params?: { companyId?: string; siteId?: string }): Promise<PTORecord[]> => {
  const response = await api.get('/pto', {
    params: {
      company_id: params?.companyId && params.companyId !== 'all-data' ? params.companyId : undefined,
      site_id: params?.siteId || undefined,
    },
  });
  return Array.isArray(response.data) ? response.data.map((item) => ({ ...item, id: item.pto_id })) : [];
};
