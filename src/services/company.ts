import api from './axios';
import type { Company } from '../types';
import { PRESET_COMPANIES } from '../context/CompanyContext';
import { resolveCompanyThemeKey, getThemeCompanyColors } from '../config/companyThemes';

const mapApiCompanyToFrontend = (apiComp: any): Company => {
  const defaultPreset = PRESET_COMPANIES[PRESET_COMPANIES.length - 1];
  const preset = PRESET_COMPANIES.find(
    (c) =>
      c.company_id === apiComp.company_id ||
      c.id === apiComp.company_id ||
      c.name.toLowerCase() === apiComp.company_name?.toLowerCase() ||
      c.code.toLowerCase() === apiComp.short_name?.toLowerCase()
  ) || defaultPreset;

  const resolvedThemeKey = resolveCompanyThemeKey({
    theme_key: apiComp.theme_key,
    company_id: apiComp.company_id,
    code: apiComp.short_name,
    short_name: apiComp.short_name,
    name: apiComp.company_name,
    company_name: apiComp.company_name,
  });

  return {
    ...preset,
    ...getThemeCompanyColors(resolvedThemeKey),
    id: apiComp.company_id,
    name: apiComp.company_name,
    code: apiComp.short_name,
    company_id: apiComp.company_id,
    company_name: apiComp.company_name,
    short_name: apiComp.short_name,
    logo: apiComp.logo ? (apiComp.logo.startsWith('http') ? apiComp.logo : preset.logo) : preset.logo,
    is_active: apiComp.is_active !== undefined ? apiComp.is_active : true,
    theme_key: resolvedThemeKey,
  };
};

export const getCompanies = async (): Promise<Company[]> => {
  try {
    const res = await api.get('/companies');
    if (res.data && Array.isArray(res.data)) {
      return res.data.map(mapApiCompanyToFrontend);
    }
    return [];
  } catch (err) {
    console.error('Error fetching companies:', err);
    throw err;
  }
};

export const getCompany = async (id: string): Promise<Company | null> => {
  try {
    const res = await api.get(`/companies/${id}`);
    if (res.data) {
      return mapApiCompanyToFrontend(res.data);
    }
    return null;
  } catch (err) {
    console.error(`Error fetching company ${id}:`, err);
    throw err;
  }
};

export const createCompany = async (data: Partial<Company>): Promise<Company> => {
  const payload = {
    company_name: data.company_name || data.name,
    short_name: data.short_name || data.code || 'TENANT',
    logo: data.logo || null,
    is_active: data.is_active !== undefined ? data.is_active : true,
    theme_key: data.theme_key || 'default',
  };
  const res = await api.post('/companies', payload);
  return mapApiCompanyToFrontend(res.data);
};

export const updateCompany = async (id: string, data: Partial<Company>): Promise<Company> => {
  const payload: any = {};
  if (data.company_name || data.name) payload.company_name = data.company_name || data.name;
  if (data.short_name || data.code) payload.short_name = data.short_name || data.code;
  if (data.logo !== undefined) payload.logo = data.logo;
  if (data.is_active !== undefined) payload.is_active = data.is_active;
  if (data.theme_key !== undefined) payload.theme_key = data.theme_key;

  const res = await api.put(`/companies/${id}`, payload);
  return mapApiCompanyToFrontend(res.data);
};


export const deleteCompany = async (id: string): Promise<{ success: boolean }> => {
  await api.delete(`/companies/${id}`);
  return { success: true };
};

export const switchCompanyTenant = async (companyId: string): Promise<{ success: boolean; activeCompany: string }> => {
  localStorage.setItem('ormp_active_company', companyId);
  return { success: true, activeCompany: companyId };
};
