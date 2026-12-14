import React, { createContext, useContext, useState, useEffect } from 'react';
import type { Company } from '../types';
import { getCompanies } from '../services/company';
import {
  applyThemePreset,
  applyEngineerTheme,
  resolveCompanyThemeKey,
  getThemeCompanyColors,
  DEFAULT_THEME,
  LAM_THEME,
  AXCELIS_THEME,
  VISHAY_THEME,
} from '../config/companyThemes';

export const PRESET_COMPANIES: Company[] = [
  {
    id: '11b9d863-b83c-4af3-8db5-b6e773f78235',
    name: 'LAM Research',
    code: 'LAM',
    company_id: '11b9d863-b83c-4af3-8db5-b6e773f78235',
    company_name: 'LAM Research',
    short_name: 'LAM',
    logo: 'https://images.unsplash.com/photo-1518770660439-4636190af475?w=120&auto=format&fit=crop&q=80',
    tagline: 'Semiconductor Equipment & Service Leader',
    primaryColor: LAM_THEME.primaryColor,
    primaryHover: LAM_THEME.primaryHover,
    secondaryColor: LAM_THEME.secondaryColor,
    accentColor: LAM_THEME.accentColor,
    accentTransparent: 'rgba(193, 18, 31, 0.15)',
    backgroundColor: LAM_THEME.backgroundColor,
    cardColor: LAM_THEME.cardColor,
    sidebarColor: LAM_THEME.sidebarColor,
    sidebarActiveColor: LAM_THEME.sidebarActiveColor,
    textColor: LAM_THEME.textColor,
    textMutedColor: LAM_THEME.textMutedColor,
    textSecondaryAccent: LAM_THEME.textSecondaryAccent,
    textOnPrimary: '#FFFFFF',
    textMainReverse: '#FFFFFF',
    borderColor: LAM_THEME.borderColor,
    theme_key: 'lam',
  },
  {
    id: 'f81bd16c-2f63-4818-a653-7486fe3f45ec',
    name: 'Axcelis Technologies(ION)',
    code: 'AXCELIS',
    company_id: 'f81bd16c-2f63-4818-a653-7486fe3f45ec',
    company_name: 'Axcelis Technologies(ION)',
    short_name: 'AXCELIS',
    logo: 'https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?w=120&auto=format&fit=crop&q=80',
    tagline: 'Ion Implantation Solutions for Semiconductor Fabrication',
    primaryColor: AXCELIS_THEME.primaryColor,
    primaryHover: AXCELIS_THEME.primaryHover,
    secondaryColor: AXCELIS_THEME.secondaryColor,
    accentColor: AXCELIS_THEME.accentColor,
    accentTransparent: 'rgba(162, 210, 255, 0.2)',
    backgroundColor: AXCELIS_THEME.backgroundColor,
    cardColor: AXCELIS_THEME.cardColor,
    sidebarColor: AXCELIS_THEME.sidebarColor,
    sidebarActiveColor: AXCELIS_THEME.sidebarActiveColor,
    textColor: AXCELIS_THEME.textColor,
    textMutedColor: AXCELIS_THEME.textMutedColor,
    textSecondaryAccent: AXCELIS_THEME.textSecondaryAccent,
    textOnPrimary: '#1E293B',
    textMainReverse: '#1E293B',
    borderColor: AXCELIS_THEME.borderColor,
    theme_key: 'axcelis',
  },
  {
    id: '725584e5-1708-40b3-a1d6-3ffbdca21316',
    name: 'Axcelis(CCS)',
    code: 'AXC(CCS)',
    company_id: '725584e5-1708-40b3-a1d6-3ffbdca21316',
    company_name: 'Axcelis(CCS)',
    short_name: 'AXC(CCS)',
    logo: 'https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?w=120&auto=format&fit=crop&q=80',
    tagline: 'Axcelis Contamination Control Solutions & Ion Services',
    primaryColor: AXCELIS_THEME.primaryColor,
    primaryHover: AXCELIS_THEME.primaryHover,
    secondaryColor: AXCELIS_THEME.secondaryColor,
    accentColor: AXCELIS_THEME.accentColor,
    accentTransparent: 'rgba(162, 210, 255, 0.2)',
    backgroundColor: AXCELIS_THEME.backgroundColor,
    cardColor: AXCELIS_THEME.cardColor,
    sidebarColor: AXCELIS_THEME.sidebarColor,
    sidebarActiveColor: AXCELIS_THEME.sidebarActiveColor,
    textColor: AXCELIS_THEME.textColor,
    textMutedColor: AXCELIS_THEME.textMutedColor,
    textSecondaryAccent: AXCELIS_THEME.textSecondaryAccent,
    textOnPrimary: '#1E293B',
    textMainReverse: '#1E293B',
    borderColor: AXCELIS_THEME.borderColor,
    theme_key: 'axcelis',
  },
  {
    id: '34d51cd0-fb63-4684-96a3-662477298678',
    name: 'Vishay Semiconductor',
    code: 'VISHAY',
    company_id: '34d51cd0-fb63-4684-96a3-662477298678',
    company_name: 'Vishay Semiconductor',
    short_name: 'VISHAY',
    logo: 'https://images.unsplash.com/photo-1518770660439-4636190af475?w=120&auto=format&fit=crop&q=80',
    tagline: 'Discrete Semiconductors & Passive Electronic Components',
    primaryColor: VISHAY_THEME.primaryColor,
    primaryHover: VISHAY_THEME.primaryHover,
    secondaryColor: VISHAY_THEME.secondaryColor,
    accentColor: VISHAY_THEME.accentColor,
    accentTransparent: 'rgba(73, 88, 103, 0.15)',
    backgroundColor: VISHAY_THEME.backgroundColor,
    cardColor: VISHAY_THEME.cardColor,
    sidebarColor: VISHAY_THEME.sidebarColor,
    sidebarActiveColor: VISHAY_THEME.sidebarActiveColor,
    textColor: VISHAY_THEME.textColor,
    textMutedColor: VISHAY_THEME.textMutedColor,
    textSecondaryAccent: VISHAY_THEME.textSecondaryAccent,
    textOnPrimary: '#FFFFFF',
    textMainReverse: '#FFFFFF',
    borderColor: VISHAY_THEME.borderColor,
    theme_key: 'vishay',
  },
  {
    id: 'all-data',
    name: 'Master All Data',
    code: 'ALL',
    company_id: 'all-data',
    company_name: 'Master All Data',
    short_name: 'ALL',
    logo: 'https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=120&auto=format&fit=crop&q=80',
    tagline: 'Aggregated Semiconductor Field Operations & Workforce Dataset',
    primaryColor: DEFAULT_THEME.primaryColor,
    primaryHover: DEFAULT_THEME.primaryHover,
    secondaryColor: DEFAULT_THEME.secondaryColor,
    accentColor: DEFAULT_THEME.accentColor,
    accentTransparent: 'rgba(221, 161, 94, 0.15)',
    backgroundColor: DEFAULT_THEME.backgroundColor,
    cardColor: DEFAULT_THEME.cardColor,
    sidebarColor: DEFAULT_THEME.sidebarColor,
    sidebarActiveColor: DEFAULT_THEME.sidebarActiveColor,
    textColor: DEFAULT_THEME.textColor,
    textMutedColor: DEFAULT_THEME.textMutedColor,
    textSecondaryAccent: DEFAULT_THEME.textSecondaryAccent,
    textOnPrimary: '#FFFFFF',
    textMainReverse: '#FFFFFF',
    borderColor: DEFAULT_THEME.borderColor,
    theme_key: 'default',
  },
];

interface CompanyContextType {
  currentCompany: Company;
  companies: Company[];
  selectedCompanyIds: string[];
  setSelectedCompanyIds: (ids: string[]) => void;
  setCompany: (companyId: string) => void;
  updateCompanyThemeState: (companyId: string, themeKey: string) => void;
  reloadCompanies: () => Promise<void>;
}

export const applyCustomThemeVars = (themeKey?: string | null) => {
  applyThemePreset(themeKey || 'default');
};

export { applyEngineerTheme };

const CompanyContext = createContext<CompanyContextType | undefined>(undefined);

export const CompanyProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [companies, setCompanies] = useState<Company[]>(PRESET_COMPANIES);
  const [currentCompany, setCurrentCompany] = useState<Company>(PRESET_COMPANIES[0]);
  const [selectedCompanyIds, setSelectedCompanyIdsState] = useState<string[]>([]);

  const applyCompanyTheme = (company?: Company | null) => {
    const key = resolveCompanyThemeKey(company);
    applyThemePreset(key);
  };

  useEffect(() => {
    applyCompanyTheme(currentCompany);
  }, [currentCompany]);

  const updateCompanyThemeState = (companyId: string, themeKey: string) => {
    const colorUpdates = getThemeCompanyColors(themeKey);
    if (companyId === 'all-data') {
      localStorage.setItem('ormp_all_data_theme_key', colorUpdates.theme_key);
    }
    setCompanies((prev) =>
      prev.map((c) =>
        c.company_id === companyId || c.id === companyId ? { ...c, ...colorUpdates } : c
      )
    );
    setCurrentCompany((prev) => {
      if (prev.company_id === companyId || prev.id === companyId) {
        const updated = { ...prev, ...colorUpdates };
        applyCompanyTheme(updated);
        return updated;
      }
      return prev;
    });
  };

  const loadCompanies = async () => {
    try {
      const list = await getCompanies().catch(() => []);
      
      // Build a unified map of companies preserving all presets and authorized user companies
      const companyMap = new Map<string, Company>();

      // 1. Seed with PRESET_COMPANIES (hydrating 'all-data' local theme preference if saved)
      const savedAllDataTheme = localStorage.getItem('ormp_all_data_theme_key');
      PRESET_COMPANIES.forEach((c) => {
        const key = (c.company_id || c.id).toLowerCase();
        if (key === 'all-data' && savedAllDataTheme) {
          companyMap.set(key, { ...c, ...getThemeCompanyColors(savedAllDataTheme) });
        } else {
          companyMap.set(key, c);
        }
      });

      // 2. Overlay companies from backend API
      if (Array.isArray(list)) {
        list.forEach((c) => {
          const key = (c.company_id || c.id || '').toLowerCase();
          if (key) {
            const existing = companyMap.get(key);
            companyMap.set(key, existing ? { ...existing, ...c } : c);
          }
        });
      }

      // 3. Ensure all companies from stored user's multi-tenant authorizations exist
      const storedUserStr = localStorage.getItem('ormp_user');
      if (storedUserStr) {
        try {
          const storedUser = JSON.parse(storedUserStr);
          if (Array.isArray(storedUser.companies)) {
            storedUser.companies.forEach((compSummary: any) => {
              const key = (compSummary.company_id || compSummary.id || '').toLowerCase();
              if (key && !companyMap.has(key)) {
                const matchingPreset = PRESET_COMPANIES.find(
                  (p) =>
                    (p.company_id || p.id).toLowerCase() === key ||
                    (compSummary.short_name && p.code.toLowerCase() === compSummary.short_name.toLowerCase()) ||
                    (compSummary.company_name && p.name.toLowerCase() === compSummary.company_name.toLowerCase())
                );
                if (matchingPreset) {
                  companyMap.set(key, matchingPreset);
                } else {
                  const defaultPreset = PRESET_COMPANIES[PRESET_COMPANIES.length - 1];
                  const resolvedKey = resolveCompanyThemeKey({
                    company_id: compSummary.company_id,
                    code: compSummary.short_name,
                    short_name: compSummary.short_name,
                    name: compSummary.company_name,
                    company_name: compSummary.company_name,
                  });
                  companyMap.set(key, {
                    ...defaultPreset,
                    ...getThemeCompanyColors(resolvedKey),
                    id: compSummary.company_id,
                    company_id: compSummary.company_id,
                    name: compSummary.company_name,
                    company_name: compSummary.company_name,
                    code: compSummary.short_name || 'TENANT',
                    short_name: compSummary.short_name || 'TENANT',
                  });
                }
              }
            });
          }
        } catch (_e) {
          // Ignore JSON parse error
        }
      }

      const combined = Array.from(companyMap.values());
      setCompanies(combined);

      const activeId = localStorage.getItem('ormp_active_company');
      const found = combined.find(
        (c) =>
          c.company_id === activeId ||
          c.id === activeId ||
          c.code?.toLowerCase() === activeId?.toLowerCase() ||
          c.short_name?.toLowerCase() === activeId?.toLowerCase() ||
          c.name?.toLowerCase() === activeId?.toLowerCase() ||
          c.company_name?.toLowerCase() === activeId?.toLowerCase()
      );
      if (found) {
        setCurrentCompany(found);
        applyCompanyTheme(found);
      } else if (combined.length > 0) {
        setCurrentCompany(combined[0]);
        applyCompanyTheme(combined[0]);
      }

      const savedSelected = localStorage.getItem('ormp_selected_company_ids');
      if (savedSelected) {
        try {
          const parsed = JSON.parse(savedSelected);
          if (Array.isArray(parsed) && parsed.length > 0) {
            setSelectedCompanyIdsState(parsed);
          }
        } catch (_e) {
          // Ignore invalid JSON
        }
      }
    } catch (err) {
      console.error('Failed to load companies in provider:', err);
    }
  };

  useEffect(() => {
    loadCompanies();
  }, []);

  const setSelectedCompanyIds = (ids: string[]) => {
    setSelectedCompanyIdsState(ids);
    localStorage.setItem('ormp_selected_company_ids', JSON.stringify(ids));
  };

  const setCompany = (companyId: string) => {
    const targetKey = (companyId || '').toLowerCase();
    const found = companies.find(
      (c) =>
        (c.id && c.id.toLowerCase() === targetKey) ||
        (c.company_id && c.company_id.toLowerCase() === targetKey) ||
        (c.code && c.code.toLowerCase() === targetKey) ||
        (c.short_name && c.short_name.toLowerCase() === targetKey) ||
        (c.name && c.name.toLowerCase() === targetKey) ||
        (c.company_name && c.company_name.toLowerCase() === targetKey)
    );
    if (found) {
      setCurrentCompany(found);
      applyCompanyTheme(found);
      localStorage.setItem('ormp_active_company', found.company_id || found.id);
    }
  };

  return (
    <CompanyContext.Provider
      value={{
        currentCompany,
        companies,
        selectedCompanyIds,
        setSelectedCompanyIds,
        setCompany,
        updateCompanyThemeState,
        reloadCompanies: loadCompanies,
      }}
    >
      {children}
    </CompanyContext.Provider>
  );
};


export const useCompany = () => {
  const context = useContext(CompanyContext);
  if (!context) {
    throw new Error('useCompany must be used within a CompanyProvider');
  }
  return context;
};

