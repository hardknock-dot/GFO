import React from 'react';
import { useNavigate } from 'react-router-dom';
import {
  Users,
  Clock,
  CheckCircle2,
  ClipboardCheck,
  TrendingUp,
  Plus,
  ListChecks,
  AlertTriangle,
  ArrowUpRight,
} from 'lucide-react';
import { ResponsiveContainer, PieChart, Pie, Cell, Tooltip } from 'recharts';
import { useTrainingOverview } from '../hooks/useTraining';
import { useCompany } from '../context/CompanyContext';
import { PageHeader } from '../components/layout/PageHeader';
import { StatCard } from '../components/common/StatCard';
import { Button } from '../components/forms/Button';
import { CardSkeleton } from '../components/common/LoadingSkeleton';
import { ErrorState } from '../components/common/ErrorState';
import { AssessmentStatusBadge, RagBadge } from '../components/training/TrainingBadges';

const RAG_COLORS: Record<string, string> = {
  GREEN: '#059669',
  AMBER: '#D97706',
  RED: '#BE1727',
};

export const TrainingOverviewPage: React.FC = () => {
  const navigate = useNavigate();
  const { currentCompany } = useCompany();
  const { data, isLoading, isError, error, refetch } = useTrainingOverview();

  if (isError) {
    const errAny = error as any;
    const status = errAny?.response?.status as number | undefined;
    const serverDetail = errAny?.response?.data?.detail as string | undefined;

    let errorTitle = 'Training Overview Unavailable';
    let errorMessage = serverDetail || 'Unable to load training metrics. Please try again.';

    if (!errAny?.response) {
      errorTitle = 'Network Error';
      errorMessage = 'Unable to reach the server. Check your connection and try again.';
    } else if (status === 401) {
      errorTitle = 'Authentication Required';
      errorMessage = 'Your session has expired or is invalid. Please sign in again.';
    } else if (status === 403) {
      errorTitle = 'Access Denied';
      errorMessage =
        serverDetail || 'Your account does not have permission to view management training metrics.';
    } else if (status && status >= 500) {
      errorTitle = 'Server Error (HTTP ' + status + ')';
      errorMessage =
        serverDetail || 'The server encountered an internal error while loading training metrics.';
    }

    return (
      <ErrorState
        title={errorTitle}
        message={errorMessage}
        onRetry={() => refetch()}
      />
    );
  }

  const ragData = [
    { name: 'GREEN', value: data?.rag_distribution.GREEN ?? 0 },
    { name: 'AMBER', value: data?.rag_distribution.AMBER ?? 0 },
    { name: 'RED', value: data?.rag_distribution.RED ?? 0 },
  ].filter((d) => d.value > 0);

  return (
    <div className="space-y-5">
      <PageHeader
        title="Training & Development"
        subtitle={`Shift training records, assessments, and RAG readiness for ${currentCompany.name}`}
        actions={
          <div className="flex flex-wrap items-center gap-2">
            <Button variant="outline" size="sm" icon={<ListChecks className="w-3.5 h-3.5" />} onClick={() => navigate('/training/assessments')}>
              All Assessments
            </Button>
            <Button size="sm" icon={<Plus className="w-3.5 h-3.5" />} onClick={() => navigate('/training/records/new')}>
              New Training Record
            </Button>
          </div>
        }
      />

      {isLoading ? (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3.5">
          {Array.from({ length: 8 }).map((_, i) => <CardSkeleton key={i} />)}
        </div>
      ) : (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3.5 items-stretch">
          <StatCard title="Engineers in Training" value={data?.total_engineers_with_training ?? 0} subtitle="With training records" icon={<Users className="w-4 h-4" />} variant="cream" onClick={() => navigate('/training/assessments')} />
          <StatCard title="Training In Progress" value={data?.training_in_progress ?? 0} subtitle="Active shift training" icon={<Clock className="w-4 h-4" />} variant="ice" />
          <StatCard title="Training Completed" value={data?.training_completed ?? 0} subtitle="Completed records" icon={<CheckCircle2 className="w-4 h-4" />} variant="sand" />
          <StatCard title="Awaiting Review" value={data?.assessments_awaiting_review ?? 0} change={`${data?.assessments_draft ?? 0} Drafts`} subtitle="Submitted assessments" icon={<ClipboardCheck className="w-4 h-4" />} variant="orange" onClick={() => navigate('/training/assessments?status=SUBMITTED')} />
          <StatCard title="Avg Approved Score" value={data?.average_approved_score != null ? `${data.average_approved_score}/70` : '—'} subtitle="Latest approved per engineer" icon={<TrendingUp className="w-4 h-4" />} variant="default" />
          <StatCard title="Green Engineers" value={data?.green_engineers ?? 0} subtitle="Score 62–70 (Approved)" icon={<CheckCircle2 className="w-4 h-4" />} variant="ice" onClick={() => navigate('/training/assessments?rag=GREEN')} />
          <StatCard title="Amber Engineers" value={data?.amber_engineers ?? 0} subtitle="Score 55–61 (Approved)" icon={<AlertTriangle className="w-4 h-4" />} variant="sand" onClick={() => navigate('/training/assessments?rag=AMBER')} />
          <StatCard title="Red Engineers" value={data?.red_engineers ?? 0} subtitle="Score 0–54 (Approved)" icon={<AlertTriangle className="w-4 h-4" />} variant="orange" onClick={() => navigate('/training/assessments?rag=RED')} />
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4 items-stretch">
        {/* RAG Distribution */}
        <div className="p-4 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] flex flex-col justify-between">
          <div>
            <h3 className="text-sm font-semibold text-[var(--color-text-primary)]">RAG Distribution (Approved)</h3>
            <p className="text-[11px] text-[var(--color-text-secondary)]">Latest approved shift assessment per engineer</p>
          </div>
          <div className="h-52 w-full flex items-center justify-center">
            {ragData.length === 0 ? (
              <span className="text-xs text-[var(--color-text-secondary)]">No approved assessments yet.</span>
            ) : (
              <ResponsiveContainer width="100%" height="100%">
                <PieChart>
                  <Pie data={ragData} dataKey="value" nameKey="name" cx="50%" cy="50%" innerRadius="52%" outerRadius="78%" paddingAngle={3} stroke="none">
                    {ragData.map((entry) => (
                      <Cell key={entry.name} fill={RAG_COLORS[entry.name]} />
                    ))}
                  </Pie>
                  <Tooltip />
                </PieChart>
              </ResponsiveContainer>
            )}
          </div>
          <div className="flex items-center justify-around pt-2 border-t border-[var(--color-border)] text-xs">
            {(['GREEN', 'AMBER', 'RED'] as const).map((key) => (
              <div key={key} className="flex items-center gap-1.5">
                <span className="w-2.5 h-2.5 rounded-full" style={{ backgroundColor: RAG_COLORS[key] }} />
                <span className="text-[var(--color-text-secondary)]">{key}</span>
                <span className="font-semibold tabular-nums">{data?.rag_distribution[key] ?? 0}</span>
              </div>
            ))}
          </div>
        </div>

        {/* Pending Management Reviews */}
        <div className="p-4 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-3">
          <div className="flex items-center justify-between">
            <h3 className="text-sm font-semibold text-[var(--color-text-primary)]">Pending Management Reviews</h3>
            <button onClick={() => navigate('/training/assessments?status=SUBMITTED')} className="text-xs font-medium text-[var(--color-primary)] hover:underline inline-flex items-center">
              View All <ArrowUpRight className="w-3 h-3 ml-0.5" />
            </button>
          </div>
          {(data?.pending_reviews || []).length === 0 ? (
            <p className="text-xs text-[var(--color-text-secondary)] py-6 text-center">No assessments awaiting review.</p>
          ) : (
            <div className="divide-y divide-[var(--color-border)]">
              {data?.pending_reviews.map((a) => (
                <button
                  key={a.id}
                  onClick={() => navigate(`/training/assessments/${a.id}`)}
                  className="w-full text-left py-2.5 flex items-center justify-between hover:bg-[var(--color-surface-subtle,#F8F9FA)] px-2 rounded-lg transition-colors"
                >
                  <div className="min-w-0">
                    <p className="text-xs font-semibold text-[var(--color-text-primary)] truncate">{a.engineer_name}</p>
                    <p className="text-[11px] text-[var(--color-text-secondary)]">{a.assessment_date} • {a.total_score ?? '—'}/70</p>
                  </div>
                  <RagBadge rag={a.rag_classification} />
                </button>
              ))}
            </div>
          )}
        </div>

        {/* Engineers Requiring Improvement */}
        <div className="p-4 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-3">
          <h3 className="text-sm font-semibold text-[var(--color-text-primary)]">Requiring Improvement (Red / Amber)</h3>
          {(data?.engineers_requiring_improvement || []).length === 0 ? (
            <p className="text-xs text-[var(--color-text-secondary)] py-6 text-center">No approved Red or Amber engineers.</p>
          ) : (
            <div className="divide-y divide-[var(--color-border)]">
              {data?.engineers_requiring_improvement.map((a) => (
                <button
                  key={a.id}
                  onClick={() => navigate(`/training/assessments/${a.id}`)}
                  className="w-full text-left py-2.5 flex items-center justify-between hover:bg-[var(--color-surface-subtle,#F8F9FA)] px-2 rounded-lg transition-colors"
                >
                  <div className="min-w-0">
                    <p className="text-xs font-semibold text-[var(--color-text-primary)] truncate">{a.engineer_name}</p>
                    <p className="text-[11px] text-[var(--color-text-secondary)]">{a.total_score ?? '—'}/70 • {a.orbit_id}</p>
                  </div>
                  <RagBadge rag={a.rag_classification} />
                </button>
              ))}
            </div>
          )}
        </div>
      </div>

      {/* Recent Assessment Activity */}
      <div className="p-4 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-3">
        <h3 className="text-sm font-semibold text-[var(--color-text-primary)]">Recent Assessment Activity</h3>
        {(data?.recent_activity || []).length === 0 ? (
          <p className="text-xs text-[var(--color-text-secondary)] py-4 text-center">No assessment activity yet.</p>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-xs">
              <thead>
                <tr className="border-b border-[var(--color-border)] text-[var(--color-text-secondary)] text-left">
                  <th className="py-2 pr-3 font-medium">Engineer</th>
                  <th className="py-2 pr-3 font-medium">Trainer</th>
                  <th className="py-2 pr-3 font-medium">Assessment Date</th>
                  <th className="py-2 pr-3 font-medium">Total</th>
                  <th className="py-2 pr-3 font-medium">RAG</th>
                  <th className="py-2 font-medium">Status</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[var(--color-border)]">
                {data?.recent_activity.map((a) => (
                  <tr
                    key={a.id}
                    onClick={() => navigate(`/training/assessments/${a.id}`)}
                    className="hover:bg-[var(--color-surface-subtle,#F8F9FA)] cursor-pointer"
                  >
                    <td className="py-2.5 pr-3 font-medium text-[var(--color-text-primary)]">{a.engineer_name}</td>
                    <td className="py-2.5 pr-3 text-[var(--color-text-secondary)]">{a.assessor_name || '—'}</td>
                    <td className="py-2.5 pr-3 tabular-nums">{a.assessment_date}</td>
                    <td className="py-2.5 pr-3 font-semibold tabular-nums">{a.total_score != null ? `${a.total_score}/70` : '—'}</td>
                    <td className="py-2.5 pr-3"><RagBadge rag={a.rag_classification} /></td>
                    <td className="py-2.5"><AssessmentStatusBadge status={a.assessment_status} /></td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
};

