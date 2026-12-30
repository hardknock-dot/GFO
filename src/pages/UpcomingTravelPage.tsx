import React, { useEffect, useMemo, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useMutation, useQuery } from '@tanstack/react-query';
import {
  ArrowLeft,
  Calendar,
  CheckCircle2,
  Clock,
  Info,
  Mail,
  MapPin,
  Plane,
  Search,
  Send,
} from 'lucide-react';
import api from '../services/axios';
import { useCompany } from '../context/CompanyContext';
import { useSite } from '../context/SiteContext';
import { PageHeader } from '../components/layout/PageHeader';
import { StatCard } from '../components/common/StatCard';
import { Button } from '../components/forms/Button';
import { PageDetailSkeleton } from '../components/common/LoadingSkeleton';
import { ErrorState } from '../components/common/ErrorState';

interface UpcomingDeploymentTravelItem {
  schedule_id: string;
  engineer_id: string;
  engineer_name: string;
  orbit_id?: string | null;
  country?: string | null;
  fab_city?: string | null;
  fab_site?: string | null;
  support_type?: string | null;
  start_date: string;
  end_date?: string | null;
  days_until: number;
  schedule_status?: string | null;
  remarks?: string | null;
}

interface UpcomingTravelResponse {
  window_days: number;
  total_count: number;
  smtp_configured: boolean;
  email_subject_preview: string;
  email_body_preview: string;
  deployments: UpcomingDeploymentTravelItem[];
}

export const UpcomingTravelPage: React.FC = () => {
  const navigate = useNavigate();
  const { currentCompany } = useCompany();
  const { isVishay, selectedSiteId } = useSite();

  const companyId =
    currentCompany.id === 'all-data' ? undefined : (currentCompany.company_id || currentCompany.id);
  const storageKey = `gfo_travel_alert_recipients_${companyId || 'all'}`;

  const [search, setSearch] = useState('');
  const [recipientsInput, setRecipientsInput] = useState('');
  const [customNote, setCustomNote] = useState('');
  const [feedback, setFeedback] = useState<{ type: 'success' | 'error'; message: string } | null>(null);

  useEffect(() => {
    try {
      const saved = localStorage.getItem(storageKey);
      setRecipientsInput(saved || '');
    } catch {
      setRecipientsInput('');
    }
  }, [storageKey]);

  const { data, isLoading, isError, refetch } = useQuery<UpcomingTravelResponse>({
    queryKey: ['upcoming-travel-2m', companyId, isVishay ? selectedSiteId : null],
    queryFn: async () => {
      const params: Record<string, string> = {};
      if (companyId) params.company_id = companyId;
      if (isVishay && selectedSiteId) params.site_id = selectedSiteId;
      const res = await api.get<UpcomingTravelResponse>('/dashboard/upcoming-travel', { params });
      return res.data;
    },
    staleTime: 0,
  });

  const sendEmailMutation = useMutation({
    mutationFn: async () => {
      const recipients = recipientsInput
        .split(/[,;\n]+/)
        .map((r) => r.trim())
        .filter(Boolean);
      const params: Record<string, string> = {};
      if (companyId) params.company_id = companyId;
      if (isVishay && selectedSiteId) params.site_id = selectedSiteId;
      const res = await api.post(
        '/dashboard/upcoming-travel/send-email',
        {
          recipients,
          custom_note: customNote.trim() || undefined,
          company_id: companyId,
        },
        { params },
      );
      return res.data;
    },
    onSuccess: (res) => {
      try {
        localStorage.setItem(storageKey, recipientsInput.trim());
      } catch {
        // ignore storage errors
      }
      setFeedback({ type: 'success', message: res.message || 'Alert email sent successfully.' });
    },
    onError: (err: any) => {
      setFeedback({
        type: 'error',
        message: err?.response?.data?.detail || 'Failed to send upcoming travel alert email.',
      });
    },
  });

  const filteredDeployments = useMemo(() => {
    const list = data?.deployments || [];
    const q = search.trim().toLowerCase();
    if (!q) return list;
    return list.filter(
      (d) =>
        d.engineer_name.toLowerCase().includes(q) ||
        (d.orbit_id || '').toLowerCase().includes(q) ||
        (d.fab_site || '').toLowerCase().includes(q) ||
        (d.fab_city || '').toLowerCase().includes(q) ||
        (d.country || '').toLowerCase().includes(q),
    );
  }, [data?.deployments, search]);

  const nextDeparture = data?.deployments?.[0];

  if (isLoading) return <PageDetailSkeleton />;

  if (isError || !data) {
    return (
      <ErrorState
        title="Unable to Load Upcoming Travel"
        message="Could not retrieve upcoming non-PTO deployments from schedules."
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
        title="Upcoming Travel (Next 2 Months)"
        subtitle={`Non-PTO deployments starting within the next ${data.window_days} days for ${currentCompany.name}`}
      />

      {/* KPI Row */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-3.5 items-stretch">
        <StatCard
          title="Upcoming Deployments"
          value={data.total_count}
          subtitle="Non-PTO schedules (next 60 days)"
          icon={<Plane className="w-4 h-4" />}
          variant="sand"
        />
        <StatCard
          title="Next Departure"
          value={nextDeparture ? `${nextDeparture.days_until}d` : '—'}
          subtitle={
            nextDeparture
              ? `${nextDeparture.engineer_name} • ${nextDeparture.start_date}`
              : 'No deployments in window'
          }
          icon={<Clock className="w-4 h-4" />}
          variant="ice"
        />
        <StatCard
          title="Email Alert Service"
          value={data.smtp_configured ? 'Ready' : 'Setup Needed'}
          subtitle={
            data.smtp_configured
              ? 'SMTP configured for automated alerts'
              : 'Add SMTP env vars on backend'
          }
          icon={<Mail className="w-4 h-4" />}
          variant={data.smtp_configured ? 'green' : 'amber'}
        />
      </div>

      {feedback && (
        <div
          className={`p-3.5 rounded-xl border text-xs flex items-start gap-2 ${
            feedback.type === 'success'
              ? 'bg-emerald-50 border-emerald-200 text-emerald-800'
              : 'bg-red-50 border-red-200 text-[#BE1727]'
          }`}
        >
          {feedback.type === 'success' ? (
            <CheckCircle2 className="w-4 h-4 shrink-0 mt-0.5" />
          ) : (
            <Info className="w-4 h-4 shrink-0 mt-0.5" />
          )}
          <span>{feedback.message}</span>
        </div>
      )}

      {/* Email Alert Generator & Sender */}
      <section
        style={{
          backgroundColor: 'var(--color-surface-card, #FFFFFF)',
          borderColor: 'var(--color-border, #E2E8F0)',
        }}
        className="border rounded-xl shadow-[var(--shadow-card)] overflow-hidden"
      >
        <div className="h-1 w-full" style={{ backgroundColor: 'var(--color-primary, #BE1727)' }} />
        <div
          style={{
            backgroundColor: 'var(--color-surface-subtle, #F8F9FA)',
            borderColor: 'var(--color-border, #E2E8F0)',
          }}
          className="px-5 py-3.5 border-b flex flex-col sm:flex-row sm:items-center justify-between gap-2"
        >
          <div className="flex items-center gap-2">
            <Mail className="w-4 h-4" style={{ color: 'var(--color-primary, #BE1727)' }} />
            <div>
              <h2 className="text-sm font-semibold" style={{ color: 'var(--color-text-primary, #27343A)' }}>
                Automated Travel Alert Email
              </h2>
              <p className="text-[11px]" style={{ color: 'var(--color-text-secondary, #737D83)' }}>
                Assign recipient emails and send the auto-generated deployment readiness checklist template.
              </p>
            </div>
          </div>
          <Button
            size="sm"
            icon={<Send className="w-3.5 h-3.5" />}
            loading={sendEmailMutation.isPending}
            onClick={() => {
              setFeedback(null);
              if (!recipientsInput.trim()) {
                setFeedback({ type: 'error', message: 'Please enter at least one recipient email address.' });
                return;
              }
              sendEmailMutation.mutate();
            }}
          >
            Send Alert Email
          </Button>
        </div>

        <div className="p-5 grid grid-cols-1 lg:grid-cols-2 gap-4 text-xs">
          <div className="space-y-3">
            <div>
              <label className="block font-medium mb-1" style={{ color: 'var(--color-text-primary, #27343A)' }}>
                Recipient Email(s) *
              </label>
              <textarea
                rows={2}
                value={recipientsInput}
                onChange={(e) => setRecipientsInput(e.target.value)}
                placeholder="ops@company.com, travel.desk@company.com"
                style={{
                  backgroundColor: 'var(--color-surface-card, #FFFFFF)',
                  borderColor: 'var(--color-border, #E2E8F0)',
                  color: 'var(--color-text-primary, #27343A)',
                }}
                className="w-full p-2.5 rounded-lg border focus:outline-none focus:ring-2 focus:ring-[var(--color-primary,#BE1727)]/20"
              />
              <p className="text-[11px] mt-1" style={{ color: 'var(--color-text-secondary, #737D83)' }}>
                Separate multiple emails with commas. Saved automatically for this company.
              </p>
            </div>
            <div>
              <label className="block font-medium mb-1" style={{ color: 'var(--color-text-primary, #27343A)' }}>
                Optional Custom Note
              </label>
              <textarea
                rows={2}
                value={customNote}
                onChange={(e) => setCustomNote(e.target.value)}
                placeholder="e.g., Please prioritize visa renewals for Taiwan deployments..."
                style={{
                  backgroundColor: 'var(--color-surface-card, #FFFFFF)',
                  borderColor: 'var(--color-border, #E2E8F0)',
                  color: 'var(--color-text-primary, #27343A)',
                }}
                className="w-full p-2.5 rounded-lg border focus:outline-none focus:ring-2 focus:ring-[var(--color-primary,#BE1727)]/20"
              />
            </div>
          </div>

          <div className="space-y-2">
            <p className="font-medium" style={{ color: 'var(--color-text-primary, #27343A)' }}>
              Auto-Generated Template Preview
            </p>
            <div
              style={{
                backgroundColor: 'var(--color-surface-subtle, #F8F9FA)',
                borderColor: 'var(--color-border, #E2E8F0)',
              }}
              className="p-3 rounded-lg border space-y-1.5"
            >
              <p className="text-[11px] font-semibold" style={{ color: 'var(--color-text-primary, #27343A)' }}>
                Subject: {data.email_subject_preview}
              </p>
              <pre
                style={{ color: 'var(--color-text-secondary, #737D83)' }}
                className="text-[11px] whitespace-pre-wrap font-sans max-h-40 overflow-y-auto leading-relaxed"
              >
                {data.email_body_preview}
              </pre>
            </div>
          </div>
        </div>
      </section>

      {/* Deployments Table */}
      <section
        style={{
          backgroundColor: 'var(--color-surface-card, #FFFFFF)',
          borderColor: 'var(--color-border, #E2E8F0)',
        }}
        className="border rounded-xl shadow-[var(--shadow-card)] overflow-hidden"
      >
        <div
          style={{ borderColor: 'var(--color-border, #E2E8F0)' }}
          className="p-3.5 border-b flex flex-col sm:flex-row sm:items-center justify-between gap-3"
        >
          <h3 className="text-sm font-semibold" style={{ color: 'var(--color-text-primary, #27343A)' }}>
            Scheduled Deployments ({filteredDeployments.length})
          </h3>
          <div className="relative w-full sm:w-72">
            <Search
              style={{ color: 'var(--color-text-secondary, #737D83)' }}
              className="w-3.5 h-3.5 absolute left-3 top-1/2 -translate-y-1/2"
            />
            <input
              type="text"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder="Search engineer, fab, city, country..."
              style={{
                backgroundColor: 'var(--color-surface-subtle, #F8F9FA)',
                borderColor: 'var(--color-border, #E2E8F0)',
                color: 'var(--color-text-primary, #27343A)',
              }}
              className="w-full h-8 pl-8 pr-3 rounded-lg border text-xs focus:outline-none focus:ring-2 focus:ring-[var(--color-primary,#BE1727)]/20"
            />
          </div>
        </div>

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
                <th className="py-2.5 px-4 font-semibold">Engineer</th>
                <th className="py-2.5 px-4 font-semibold">Orbit ID</th>
                <th className="py-2.5 px-4 font-semibold">Destination</th>
                <th className="py-2.5 px-4 font-semibold">Start Date</th>
                <th className="py-2.5 px-4 font-semibold">End Date</th>
                <th className="py-2.5 px-4 font-semibold text-right">Days Away</th>
                <th className="py-2.5 px-4 font-semibold">Support Type</th>
              </tr>
            </thead>
            <tbody style={{ borderColor: 'var(--color-border, #E2E8F0)' }} className="divide-y">
              {filteredDeployments.length === 0 ? (
                <tr>
                  <td colSpan={7} className="py-10 text-center" style={{ color: 'var(--color-text-secondary, #737D83)' }}>
                    No non-PTO deployments scheduled within the next 2 months.
                  </td>
                </tr>
              ) : (
                filteredDeployments.map((d) => {
                  const dest = [d.fab_site, d.fab_city, d.country].filter(Boolean).join(', ') || '—';
                  return (
                    <tr
                      key={d.schedule_id}
                      onClick={() => navigate(`/schedule/${d.schedule_id}`)}
                      className="hover:bg-black/[0.02] dark:hover:bg-white/[0.03] cursor-pointer transition-colors"
                    >
                      <td className="py-3 px-4 font-semibold" style={{ color: 'var(--color-text-primary, #27343A)' }}>
                        {d.engineer_name}
                      </td>
                      <td className="py-3 px-4 font-mono" style={{ color: 'var(--color-text-secondary, #737D83)' }}>
                        {d.orbit_id || '—'}
                      </td>
                      <td className="py-3 px-4" style={{ color: 'var(--color-text-primary, #27343A)' }}>
                        <span className="inline-flex items-center gap-1">
                          <MapPin className="w-3 h-3 shrink-0" style={{ color: 'var(--color-primary, #BE1727)' }} />
                          {dest}
                        </span>
                      </td>
                      <td className="py-3 px-4 tabular-nums" style={{ color: 'var(--color-text-primary, #27343A)' }}>
                        <span className="inline-flex items-center gap-1">
                          <Calendar className="w-3 h-3 text-[#8FAABD]" />
                          {d.start_date}
                        </span>
                      </td>
                      <td className="py-3 px-4 tabular-nums" style={{ color: 'var(--color-text-secondary, #737D83)' }}>
                        {d.end_date || 'Ongoing'}
                      </td>
                      <td className="py-3 px-4 text-right font-semibold tabular-nums" style={{ color: 'var(--color-primary, #BE1727)' }}>
                        {d.days_until}d
                      </td>
                      <td className="py-3 px-4" style={{ color: 'var(--color-text-secondary, #737D83)' }}>
                        {d.support_type || '—'}
                      </td>
                    </tr>
                  );
                })
              )}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
};

