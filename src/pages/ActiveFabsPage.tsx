import React, { useMemo, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import { ArrowLeft, Building2, CalendarRange, CheckCircle2, MapPin, Search, Users } from 'lucide-react';
import api from '../services/axios';
import { useCompany } from '../context/CompanyContext';
import { useSite } from '../context/SiteContext';
import { PageHeader } from '../components/layout/PageHeader';
import { StatCard } from '../components/common/StatCard';
import { Button } from '../components/forms/Button';
import { CardSkeleton } from '../components/common/LoadingSkeleton';
import { ErrorState } from '../components/common/ErrorState';

interface FabSummaryItem {
  fab_key: string;
  fab_name: string;
  country?: string | null;
  fab_city?: string | null;
  total_deployments: number;
  active_deployments: number;
  distinct_engineers: number;
  active_distinct_engineers: number;
  is_active: boolean;
}

interface ActiveFabsSummaryResponse {
  total_fabs: number;
  active_fabs: number;
  total_deployments: number;
  active_deployments: number;
  total_distinct_engineers: number;
  fabs: FabSummaryItem[];
}

type StatusFilter = 'ALL' | 'ACTIVE' | 'INACTIVE';

export const ActiveFabsPage: React.FC = () => {
  const navigate = useNavigate();
  const { currentCompany } = useCompany();
  const { isVishay, selectedSiteId } = useSite();

  const companyId =
    currentCompany.id === 'all-data' ? undefined : (currentCompany.company_id || currentCompany.id);

  const [search, setSearch] = useState('');
  const [statusFilter, setStatusFilter] = useState<StatusFilter>('ALL');

  const { data, isLoading, isError, refetch } = useQuery<ActiveFabsSummaryResponse>({
    queryKey: ['active-fabs-summary', companyId, isVishay ? selectedSiteId : null],
    queryFn: async () => {
      const params: Record<string, string> = {};
      if (companyId) params.company_id = companyId;
      if (isVishay && selectedSiteId) params.site_id = selectedSiteId;
      const res = await api.get<ActiveFabsSummaryResponse>('/dashboard/fabs', { params });
      return res.data;
    },
    staleTime: 0,
  });

  const filteredFabs = useMemo(() => {
    const list = data?.fabs || [];
    const q = search.trim().toLowerCase();
    return list.filter((f) => {
      if (statusFilter === 'ACTIVE' && !f.is_active) return false;
      if (statusFilter === 'INACTIVE' && f.is_active) return false;
      if (!q) return true;
      return (
        f.fab_name.toLowerCase().includes(q) ||
        (f.fab_city || '').toLowerCase().includes(q) ||
        (f.country || '').toLowerCase().includes(q)
      );
    });
  }, [data?.fabs, search, statusFilter]);

  if (isError) {
    return (
      <ErrorState
        title="Unable to Load Fabs"
        message="Failed to retrieve distinct fabs from schedules. Please try again."
        onRetry={() => refetch()}
      />
    );
  }

  return (
    <div className="space-y-5 pb-10">
      <div className="flex items-center justify-between gap-2">
        <Button
          variant="outline"
          size="sm"
          icon={<ArrowLeft className="w-4 h-4" />}
          onClick={() => navigate('/dashboard')}
        >
          Back to Dashboard
        </Button>
      </div>

      <PageHeader
        title="Distinct Fabs Overview"
        subtitle={`All customer fabs from schedules with deployment and distinct engineer counts for ${currentCompany.name}`}
      />

      {isLoading ? (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3.5">
          {Array.from({ length: 4 }).map((_, i) => (
            <CardSkeleton key={i} />
          ))}
        </div>
      ) : (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3.5 items-stretch">
          <StatCard
            title="Distinct Fabs"
            value={data?.total_fabs ?? 0}
            subtitle="Unique fabs across schedules"
            icon={<Building2 className="w-4 h-4" />}
            variant="cream"
          />
          <StatCard
            title="Active Fabs Now"
            value={data?.active_fabs ?? 0}
            subtitle="With ongoing deployments"
            icon={<CheckCircle2 className="w-4 h-4" />}
            variant="ice"
          />
          <StatCard
            title="Total Deployments"
            value={data?.total_deployments ?? 0}
            change={`${data?.active_deployments ?? 0} Active`}
            changeType="positive"
            subtitle="Excluding PTO & cancelled"
            icon={<CalendarRange className="w-4 h-4" />}
            variant="sand"
          />
          <StatCard
            title="Distinct Engineers"
            value={data?.total_distinct_engineers ?? 0}
            subtitle="Assigned across listed fabs"
            icon={<Users className="w-4 h-4" />}
            variant="default"
          />
        </div>
      )}

      {/* Search & Status Filter Bar */}
      <div
        style={{
          backgroundColor: 'var(--color-surface-card, #FFFFFF)',
          borderColor: 'var(--color-border, #E2E8F0)',
        }}
        className="p-3.5 border rounded-xl shadow-[var(--shadow-card)] flex flex-col sm:flex-row sm:items-center justify-between gap-3"
      >
        <div className="relative flex-1 max-w-md">
          <Search
            style={{ color: 'var(--color-text-secondary, #737D83)' }}
            className="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2"
          />
          <input
            type="text"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Search by fab name, city, or country..."
            style={{
              backgroundColor: 'var(--color-surface-subtle, #F8F9FA)',
              borderColor: 'var(--color-border, #E2E8F0)',
              color: 'var(--color-text-primary, #27343A)',
            }}
            className="w-full h-9 pl-9 pr-3 rounded-lg border text-xs focus:outline-none focus:ring-2 focus:ring-[var(--color-primary,#BE1727)]/20"
          />
        </div>

        <div
          style={{
            backgroundColor: 'var(--color-surface-subtle, #F8F9FA)',
            borderColor: 'var(--color-border, #E2E8F0)',
          }}
          className="inline-flex rounded-lg border p-0.5 text-[11px]"
        >
          {(
            [
              { id: 'ALL', label: `All (${data?.total_fabs ?? 0})` },
              { id: 'ACTIVE', label: `Active (${data?.active_fabs ?? 0})` },
              { id: 'INACTIVE', label: `Past (${(data?.total_fabs ?? 0) - (data?.active_fabs ?? 0)})` },
            ] as const
          ).map((opt) => {
            const active = statusFilter === opt.id;
            return (
              <button
                key={opt.id}
                type="button"
                onClick={() => setStatusFilter(opt.id)}
                style={
                  active
                    ? {
                        backgroundColor: 'var(--color-primary, #BE1727)',
                        color: '#FFFFFF',
                      }
                    : {
                        color: 'var(--color-text-secondary, #737D83)',
                      }
                }
                className="px-3 py-1.5 rounded-md font-semibold transition-colors whitespace-nowrap"
              >
                {opt.label}
              </button>
            );
          })}
        </div>
      </div>

      {/* Distinct Fabs Table */}
      <div
        style={{
          backgroundColor: 'var(--color-surface-card, #FFFFFF)',
          borderColor: 'var(--color-border, #E2E8F0)',
        }}
        className="border rounded-xl shadow-[var(--shadow-card)] overflow-hidden"
      >
        <div className="h-1 w-full" style={{ backgroundColor: 'var(--color-primary, #BE1727)' }} />
        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs">
            <thead
              style={{
                backgroundColor: 'var(--color-surface-subtle, #F8F9FA)',
                borderColor: 'var(--color-border, #E2E8F0)',
                color: 'var(--color-text-secondary, #737D83)',
              }}
              className="border-b"
            >
              <tr>
                <th className="py-3 px-4 font-semibold">Fab Name</th>
                <th className="py-3 px-4 font-semibold">Location</th>
                <th className="py-3 px-4 font-semibold">Status</th>
                <th className="py-3 px-4 font-semibold text-right">Total Deployments</th>
                <th className="py-3 px-4 font-semibold text-right">Active Deployments</th>
                <th className="py-3 px-4 font-semibold text-right">Distinct Engineers</th>
                <th className="py-3 px-4 font-semibold text-right">Active Engineers</th>
              </tr>
            </thead>
            <tbody
              style={{ borderColor: 'var(--color-border, #E2E8F0)' }}
              className="divide-y"
            >
              {isLoading ? (
                Array.from({ length: 6 }).map((_, rIdx) => (
                  <tr key={`fab-skel-${rIdx}`} className="animate-pulse">
                    <td className="py-3 px-4"><div className="h-4 w-36 bg-slate-200/80 dark:bg-slate-800 rounded" /></td>
                    <td className="py-3 px-4"><div className="h-4 w-28 bg-slate-200/80 dark:bg-slate-800 rounded" /></td>
                    <td className="py-3 px-4"><div className="h-5 w-16 bg-slate-200/80 dark:bg-slate-800 rounded-full" /></td>
                    <td className="py-3 px-4 text-right"><div className="h-4 w-10 ml-auto bg-slate-200/80 dark:bg-slate-800 rounded" /></td>
                    <td className="py-3 px-4 text-right"><div className="h-4 w-10 ml-auto bg-slate-200/80 dark:bg-slate-800 rounded" /></td>
                    <td className="py-3 px-4 text-right"><div className="h-4 w-10 ml-auto bg-slate-200/80 dark:bg-slate-800 rounded" /></td>
                    <td className="py-3 px-4 text-right"><div className="h-4 w-10 ml-auto bg-slate-200/80 dark:bg-slate-800 rounded" /></td>
                  </tr>
                ))
              ) : filteredFabs.length === 0 ? (
                <tr>
                  <td colSpan={7} className="py-12 text-center">
                    <Building2
                      className="w-7 h-7 mx-auto mb-2 opacity-50"
                      style={{ color: 'var(--color-text-secondary, #737D83)' }}
                    />
                    <p className="text-xs font-semibold" style={{ color: 'var(--color-text-primary, #27343A)' }}>
                      No Matching Fabs Found
                    </p>
                    <p className="text-[11px] mt-0.5" style={{ color: 'var(--color-text-secondary, #737D83)' }}>
                      Try adjusting your search or filter.
                    </p>
                  </td>
                </tr>
              ) : (
                filteredFabs.map((fab) => (
                  <tr
                    key={fab.fab_key}
                    onClick={() => navigate('/schedule')}
                    className="hover:bg-black/[0.02] dark:hover:bg-white/[0.03] cursor-pointer transition-colors"
                  >
                    <td className="py-3 px-4 font-semibold" style={{ color: 'var(--color-text-primary, #27343A)' }}>
                      <div className="flex items-center gap-2">
                        <Building2 className="w-3.5 h-3.5 shrink-0" style={{ color: 'var(--color-primary, #BE1727)' }} />
                        <span>{fab.fab_name}</span>
                      </div>
                    </td>
                    <td className="py-3 px-4" style={{ color: 'var(--color-text-secondary, #737D83)' }}>
                      <div className="flex items-center gap-1">
                        <MapPin className="w-3 h-3 shrink-0" />
                        <span>
                          {[fab.fab_city, fab.country].filter(Boolean).join(', ') || '—'}
                        </span>
                      </div>
                    </td>
                    <td className="py-3 px-4">
                      {fab.is_active ? (
                        <span className="inline-flex items-center px-2 py-0.5 rounded-full text-[11px] font-semibold bg-emerald-50 text-emerald-700 border border-emerald-200">
                          Active
                        </span>
                      ) : (
                        <span className="inline-flex items-center px-2 py-0.5 rounded-full text-[11px] font-medium bg-slate-100 text-slate-600 border border-slate-200">
                          Past
                        </span>
                      )}
                    </td>
                    <td className="py-3 px-4 text-right font-semibold tabular-nums" style={{ color: 'var(--color-text-primary, #27343A)' }}>
                      {fab.total_deployments}
                    </td>
                    <td className="py-3 px-4 text-right font-semibold tabular-nums" style={{ color: 'var(--color-primary, #BE1727)' }}>
                      {fab.active_deployments}
                    </td>
                    <td className="py-3 px-4 text-right font-semibold tabular-nums" style={{ color: 'var(--color-text-primary, #27343A)' }}>
                      {fab.distinct_engineers}
                    </td>
                    <td className="py-3 px-4 text-right tabular-nums" style={{ color: 'var(--color-text-secondary, #737D83)' }}>
                      {fab.active_distinct_engineers}
                    </td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};

