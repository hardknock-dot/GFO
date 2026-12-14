import React, { createContext, useContext, useEffect, useMemo, useState } from 'react';
import { useCompany } from './CompanyContext';
import { useAuth } from './AuthContext';
import { getMySites, type CompanySite } from '../services/sites';

interface SiteContextValue {
  sites: CompanySite[];
  selectedSiteId: string | null;
  selectedSite: CompanySite | null;
  setSelectedSiteId: (siteId: string | null) => void;
  isVishay: boolean;
  isLoading: boolean;
  error: string | null;
  reloadSites: () => Promise<void>;
}

const SiteContext = createContext<SiteContextValue | undefined>(undefined);

const isVishayCompany = (company: any) =>
  `${company?.short_name || ''} ${company?.company_name || company?.name || ''}`.toLowerCase().includes('vishay');

export const SiteProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { currentCompany } = useCompany();
  const { user } = useAuth();
  const isVishay = isVishayCompany(currentCompany);
  const storageKey = `ormp_active_site:${user?.id || 'anonymous'}:${currentCompany?.company_id || currentCompany?.id || 'none'}`;
  const [sites, setSites] = useState<CompanySite[]>([]);
  const [selectedSiteId, setSelectedSiteIdState] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const reloadSites = async () => {
    if (!user || !isVishay) {
      setSites([]);
      setSelectedSiteIdState(null);
      return;
    }
    setIsLoading(true);
    setError(null);
    try {
      const available = (await getMySites()).filter((site) => site.is_active);
      setSites(available);
      // A company/site session starts at the full authorized scope. A user can
      // narrow it from the header, but a stale VNL/VSIG choice must not become
      // the default after login or company changes.
      setSelectedSiteIdState(null);
      localStorage.removeItem(storageKey);
    } catch (_err) {
      setSites([]);
      setSelectedSiteIdState(null);
      setError('Unable to load authorized Vishay sites.');
    } finally {
      setIsLoading(false);
    }
  };

  useEffect(() => {
    reloadSites();
  }, [user?.id, currentCompany?.company_id, currentCompany?.id, isVishay]);

  const setSelectedSiteId = (siteId: string | null) => {
    if (siteId !== null && !sites.some((site) => site.site_id === siteId)) return;
    setSelectedSiteIdState(siteId);
    if (siteId) localStorage.setItem(storageKey, siteId);
    else localStorage.removeItem(storageKey);
  };

  const value = useMemo(() => ({
    sites,
    selectedSiteId,
    selectedSite: sites.find((site) => site.site_id === selectedSiteId) || null,
    setSelectedSiteId,
    isVishay,
    isLoading,
    error,
    reloadSites,
  }), [sites, selectedSiteId, isVishay, isLoading, error, storageKey]);

  return <SiteContext.Provider value={value}>{children}</SiteContext.Provider>;
};

export const useSite = () => {
  const context = useContext(SiteContext);
  if (!context) throw new Error('useSite must be used within a SiteProvider');
  return context;
};
