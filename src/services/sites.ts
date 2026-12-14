import api from './axios';

export interface CompanySite {
  site_id: string;
  company_id: string;
  site_code: string;
  site_name: string;
  country: string;
  city?: string | null;
  is_active: boolean;
}

export interface FabWaferCapability {
  capability_id: string;
  site_id: string;
  wafer_size_mm: number;
  created_at: string;
}

export interface UserSiteAccess {
  user_site_access_id: string;
  user_id: string;
  site_id: string;
  access_level: 'READ' | 'WRITE';
  is_active: boolean;
  granted_by: string;
  updated_by?: string | null;
  created_at: string;
  updated_at: string;
}

export interface SiteAccessAssignment extends UserSiteAccess {
  id?: string;
  access_id: string;
  user_name: string;
  user_email: string;
  site_code: string;
  site_name: string;
}

export interface EligibleSiteAccessUser {
  user_id: string;
  full_name: string;
  email: string;
  role: string;
  company_id?: string | null;
}

export interface SiteAccessPage {
  items: SiteAccessAssignment[];
  page: number;
  page_size: number;
  total: number;
  total_pages: number;
}

export const getMySites = async (): Promise<CompanySite[]> => {
  const response = await api.get('/sites/me');
  return Array.isArray(response.data) ? response.data : [];
};

export const getSiteCapabilities = async (siteId: string): Promise<FabWaferCapability[]> => {
  const response = await api.get(`/sites/${siteId}/capabilities`);
  return Array.isArray(response.data) ? response.data : [];
};

export const getSiteAccess = async (params?: {
  site_id?: string;
  page?: number;
  page_size?: number;
}): Promise<SiteAccessPage> => (await api.get('/sites/access', { params })).data;

export const getEligibleSiteAccessUsers = async (): Promise<EligibleSiteAccessUser[]> => {
  const response = await api.get('/sites/access/eligible-users');
  return Array.isArray(response.data) ? response.data : [];
};

export const grantSiteAccess = async (payload: {
  user_id: string;
  site_id: string;
  access_level: 'READ' | 'WRITE';
  is_active: boolean;
}): Promise<UserSiteAccess> => (await api.post('/sites/access', payload)).data;

export const updateSiteAccess = async (
  accessId: string,
  payload: { access_level?: 'READ' | 'WRITE'; is_active?: boolean },
): Promise<UserSiteAccess> => (await api.put(`/sites/access/${accessId}`, payload)).data;

export const revokeSiteAccess = async (accessId: string): Promise<void> => {
  await api.delete(`/sites/access/${accessId}`);
};
