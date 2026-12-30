import { useQuery, useMutation, useQueryClient, keepPreviousData } from '@tanstack/react-query';
import {
  getSchedules,
  getScheduleById,
  createSchedule,
  updateSchedule,
  deleteSchedule,
  updateScheduleCommentStatus,
  markScheduleCommentAddressed,
} from '../services/schedule';
import type { Schedule } from '../types';
import { useCompany } from '../context/CompanyContext';

import { useEffect } from 'react';
import { useSite } from '../context/SiteContext';

export const useSchedule = (params?: any) => {
  const queryClient = useQueryClient();
  const { currentCompany } = useCompany();
  const { isVishay, selectedSiteId } = useSite();
  const companyId = currentCompany?.company_id || currentCompany?.id;
  const activeCompanyId = (companyId && companyId !== 'all-data') ? companyId : undefined;

  const engineerId = params?.engineerId || params?.engineer_id || undefined;
  const siteScoped = params?.siteScoped === true;
  const siteId = params?.siteId || params?.site_id || (siteScoped && isVishay ? selectedSiteId : undefined);
  const targetCompanyId = params?.companyId !== undefined
    ? params.companyId
    : (params?.company_id !== undefined
        ? params.company_id
        : (engineerId ? undefined : activeCompanyId));
  const currentPage = params?.page || 1;
  const pageSize = params?.pageSize || params?.page_size || 20;
  const search = params?.search || '';
  const status = params?.status || params?.schedule_status || '';
  const category = params?.category || params?.schedule_category || '';
  const hasComments = params?.hasComments !== undefined ? params.hasComments : (params?.has_comments !== undefined ? params.has_comments : undefined);
  const commentAdressal = params?.commentAdressal !== undefined ? params.commentAdressal : (params?.comment_adressal !== undefined ? params.comment_adressal : undefined);

  const queryParams = {
    page: currentPage,
    page_size: pageSize,
    search: search || undefined,
    schedule_status: status || undefined,
    schedule_category: category || undefined,
    company_id: targetCompanyId,
    engineer_id: engineerId,
    site_id: siteId || undefined,
    has_comments: hasComments,
    comment_adressal: commentAdressal,
  };

  const query = useQuery({
    queryKey: ['schedules', targetCompanyId, engineerId, siteId, currentPage, pageSize, search, status, category, hasComments, commentAdressal],
    queryFn: () => getSchedules(queryParams),
    placeholderData: keepPreviousData,
    staleTime: 0,
  });

  useEffect(() => {
    if (query.data && currentPage < query.data.totalPages) {
      const nextPageParams = { ...queryParams, page: currentPage + 1 };
      queryClient.prefetchQuery({
        queryKey: ['schedules', targetCompanyId, engineerId, siteId, currentPage + 1, pageSize, search, status, category],
        queryFn: () => getSchedules(nextPageParams),
        staleTime: 1000 * 60 * 5,
      });
    }
  }, [query.data?.totalPages, currentPage, targetCompanyId, engineerId, siteId, pageSize, search, status, category, queryClient]);

  return query;
};

export const useSchedules = useSchedule;

export const useScheduleDetail = (id: string) => {
  return useQuery({
    queryKey: ['schedule', id],
    queryFn: () => getScheduleById(id),
    enabled: !!id,
  });
};

export const useCreateSchedule = () => {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ engineerId, data }: { engineerId: string; data: Partial<Schedule> }) => createSchedule(engineerId, data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['schedules'] });
      queryClient.invalidateQueries({ queryKey: ['dashboard'] });
    },
  });
};

export const useUpdateSchedule = () => {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ id, data }: { id: string; data: Partial<Schedule> }) => updateSchedule(id, data),
    onSuccess: (_, variables) => {
      queryClient.invalidateQueries({ queryKey: ['schedules'] });
      queryClient.invalidateQueries({ queryKey: ['schedule', variables.id] });
      queryClient.invalidateQueries({ queryKey: ['dashboard'] });
    },
  });
};

export const useMarkScheduleCommentAddressed = () => {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (scheduleId: string) => markScheduleCommentAddressed(scheduleId),
    onSuccess: (_, scheduleId) => {
      queryClient.invalidateQueries({ queryKey: ['schedules'] });
      queryClient.invalidateQueries({ queryKey: ['schedule', scheduleId] });
      queryClient.invalidateQueries({ queryKey: ['dashboard'] });
      queryClient.invalidateQueries({ queryKey: ['company-operational-alerts'] });
      queryClient.invalidateQueries({ queryKey: ['engineer'] });
      queryClient.invalidateQueries({ queryKey: ['engineer-me'] });
    },
  });
};

export const useUpdateScheduleCommentStatus = () => {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ id, commentStatus, commentAdressal }: { id: string; commentStatus?: string; commentAdressal?: boolean | null }) => {
      const param = commentAdressal !== undefined ? commentAdressal : (commentStatus === 'UNADDRESSED' ? false : null);
      return updateScheduleCommentStatus(id, param);
    },
    onSuccess: (_, variables) => {
      queryClient.invalidateQueries({ queryKey: ['schedules'] });
      queryClient.invalidateQueries({ queryKey: ['schedule', variables.id] });
      queryClient.invalidateQueries({ queryKey: ['dashboard'] });
      queryClient.invalidateQueries({ queryKey: ['company-operational-alerts'] });
      queryClient.invalidateQueries({ queryKey: ['engineer'] });
      queryClient.invalidateQueries({ queryKey: ['engineer-me'] });
    },
  });
};

export const useDeleteSchedule = () => {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (id: string) => deleteSchedule(id),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['schedules'] });
      queryClient.invalidateQueries({ queryKey: ['dashboard'] });
    },
  });
};

