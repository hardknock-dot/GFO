import api from './axios';

export type TransferStatus = 'PENDING' | 'APPROVED' | 'REJECTED' | 'CANCELLED';

export interface EngineerSiteTransferRequest {
  id?: string;
  transfer_request_id: string;
  engineer_id: string;
  engineer_name?: string | null;
  company_id: string;
  source_site_id: string;
  destination_site_id: string;
  source_site_code?: string | null;
  destination_site_code?: string | null;
  requested_effective_date: string;
  requested_by: string;
  requested_by_name?: string | null;
  requested_at: string;
  status: TransferStatus;
  decided_by?: string | null;
  decided_by_name?: string | null;
  decision_timestamp?: string | null;
  decision_remarks?: string | null;
  created_at?: string | null;
  updated_at?: string | null;
}

export interface TransferRequestPage {
  items: EngineerSiteTransferRequest[];
  page: number;
  page_size: number;
  total: number;
  total_pages: number;
}

export const getTransferRequests = async (params?: {
  status?: TransferStatus;
  page?: number;
  page_size?: number;
}): Promise<TransferRequestPage> => (await api.get('/engineer-site-transfer-requests', { params })).data;

export const createTransferRequest = async (payload: {
  engineer_id: string;
  destination_site_id: string;
  requested_effective_date: string;
}): Promise<EngineerSiteTransferRequest> => (await api.post('/engineer-site-transfer-requests', payload)).data;

export const approveTransferRequest = async (requestId: string, decision_remarks?: string): Promise<EngineerSiteTransferRequest> =>
  (await api.post(`/engineer-site-transfer-requests/${requestId}/approve`, decision_remarks ? { decision_remarks } : {})).data;

export const rejectTransferRequest = async (requestId: string, decision_remarks?: string): Promise<EngineerSiteTransferRequest> =>
  (await api.post(`/engineer-site-transfer-requests/${requestId}/reject`, decision_remarks ? { decision_remarks } : {})).data;

export const cancelTransferRequest = async (requestId: string, decision_remarks?: string): Promise<EngineerSiteTransferRequest> =>
  (await api.post(`/engineer-site-transfer-requests/${requestId}/cancel`, decision_remarks ? { decision_remarks } : {})).data;
