import { useQuery } from '@tanstack/react-query';
import { getPtoRecords } from '../services/pto';
import { useCompany } from '../context/CompanyContext';

export const usePto = (siteId?: string) => {
  const { currentCompany } = useCompany();
  const companyId = currentCompany?.company_id || currentCompany?.id;
  return useQuery({
    queryKey: ['pto', companyId, siteId],
    queryFn: () => getPtoRecords({ companyId, siteId }),
    staleTime: 60_000,
  });
};
