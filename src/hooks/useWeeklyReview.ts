import { useQuery } from '@tanstack/react-query';
import { getWeeklyReview } from '../services/weeklyReview';
import { useCompany } from '../context/CompanyContext';

export const useWeeklyReview = (weekStart?: string) => {
  const { currentCompany } = useCompany();
  const companyId = currentCompany.company_id || currentCompany.id;

  return useQuery({
    queryKey: ['weekly-review', companyId, weekStart],
    queryFn: () => getWeeklyReview(weekStart, companyId),
    staleTime: 60 * 1000,
  });
};
