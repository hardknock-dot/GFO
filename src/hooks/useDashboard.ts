import { useQuery, keepPreviousData } from '@tanstack/react-query';
import { getDashboardMetrics } from '../services/dashboard';
import { useCompany } from '../context/CompanyContext';
import { useSite } from '../context/SiteContext';

export const useDashboard = () => {
  const { currentCompany, selectedCompanyIds } = useCompany();
  const { isVishay, selectedSiteId } = useSite();
  const rawId = currentCompany?.company_id || currentCompany?.id;
  const isAllDataWorkspace = rawId === 'all-data';

  let queryTarget: string[] | string | undefined = undefined;

  if (isAllDataWorkspace && selectedCompanyIds && selectedCompanyIds.length > 0) {
    queryTarget = selectedCompanyIds;
  } else if (rawId && !isAllDataWorkspace) {
    queryTarget = rawId;
  }

  const cacheKey = Array.isArray(queryTarget)
    ? [...queryTarget].sort().join(',')
    : (queryTarget || 'global');
  const siteKey = isVishay ? (selectedSiteId || 'all-sites') : 'no-site-scope';

  return useQuery({
    queryKey: ['dashboard', cacheKey, siteKey],
    queryFn: () => getDashboardMetrics(queryTarget, isVishay ? selectedSiteId : null),
    placeholderData: keepPreviousData,
    staleTime: 1000 * 60 * 5,
  });
};
