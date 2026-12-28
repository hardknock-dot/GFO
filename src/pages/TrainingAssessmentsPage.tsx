import React, { useState } from 'react';
import { useNavigate, useSearchParams } from 'react-router-dom';
import { Download, Plus, Eye, ArrowLeft } from 'lucide-react';
import { useTrainingAssessments } from '../hooks/useTraining';
import { useCompany } from '../context/CompanyContext';
import { exportTrainingAssessmentsCsv } from '../services/training';
import type { TrainingAssessment } from '../services/training';
import { PageHeader } from '../components/layout/PageHeader';
import { Button } from '../components/forms/Button';
import { Table } from '../components/common/Table';
import type { Column } from '../components/common/Table';
import { AssessmentStatusBadge, RagBadge } from '../components/training/TrainingBadges';

export const TrainingAssessmentsPage: React.FC = () => {
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  const { currentCompany } = useCompany();

  const [search, setSearch] = useState('');
  const [rag, setRag] = useState(searchParams.get('rag') || 'ALL');
  const [status, setStatus] = useState(searchParams.get('status') || 'ALL');
  const [trainingStatus, setTrainingStatus] = useState('ALL');
  const [sortKey, setSortKey] = useState<string | null>('assessment_date');
  const [sortDirection, setSortDirection] = useState<'asc' | 'desc'>('desc');
  const [page, setPage] = useState(1);

  const { data, isLoading, isError, refetch } = useTrainingAssessments({
    search: search.trim() || undefined,
    rag: rag !== 'ALL' ? rag : undefined,
    assessment_status: status !== 'ALL' ? status : undefined,
    training_status: trainingStatus !== 'ALL' ? trainingStatus : undefined,
    sort_by: sortKey || undefined,
    sort_order: sortDirection,
    page,
    page_size: 20,
  });

  const handleExport = () => {
    const companyId = currentCompany.id === 'all-data' ? undefined : (currentCompany.company_id || currentCompany.id);
    exportTrainingAssessmentsCsv({
      company_id: companyId,
      assessment_status: status !== 'ALL' ? status : undefined,
      rag: rag !== 'ALL' ? rag : undefined,
    });
  };

  const columns: Column<TrainingAssessment>[] = [
    { key: 'engineer_name', header: 'Engineer Name', sortable: true, render: (a) => <span className="font-semibold">{a.engineer_name}</span> },
    { key: 'orbit_id', header: 'Orbit ID', render: (a) => <span className="font-mono text-xs">{a.orbit_id || '—'}</span> },
    { key: 'lam_id', header: 'LAM ID', render: (a) => <span className="font-mono text-xs">{a.lam_id || '—'}</span> },
    { key: 'company_name', header: 'Company' },
    { key: 'assessor_name', header: 'Trainer', render: (a) => <span>{a.assessor_name || '—'}</span> },
    { key: 'training_start_date', header: 'Start Date', render: (a) => <span className="tabular-nums">{a.training_start_date || '—'}</span> },
    { key: 'training_completion_date', header: 'Completion', render: (a) => <span className="tabular-nums">{a.training_completion_date || '—'}</span> },
    { key: 'assessment_date', header: 'Assessed', sortable: true, render: (a) => <span className="tabular-nums">{a.assessment_date}</span> },
    { key: 'total_score', header: 'Total Score', sortable: true, render: (a) => <span className="font-semibold tabular-nums">{a.total_score != null ? `${a.total_score}/70` : '—'}</span> },
    { key: 'rag_classification', header: 'RAG', sortable: true, render: (a) => <RagBadge rag={a.rag_classification} /> },
    { key: 'assessment_status', header: 'Status', sortable: true, render: (a) => <AssessmentStatusBadge status={a.assessment_status} /> },
    {
      key: 'actions',
      header: 'Actions',
      align: 'right',
      render: (a) => (
        <Button size="sm" variant="outline" icon={<Eye className="w-3.5 h-3.5" />} onClick={(e) => { e.stopPropagation(); navigate(`/training/assessments/${a.id}`); }}>
          View
        </Button>
      ),
    },
  ];

  return (
    <div className="space-y-4">
      <PageHeader
        title="Shift Training Assessments"
        subtitle="Filter, review, approve, and export shift training assessments."
        actions={
          <div className="flex flex-wrap items-center gap-2">
            <Button variant="outline" size="sm" icon={<ArrowLeft className="w-3.5 h-3.5" />} onClick={() => navigate('/training')}>
              Overview
            </Button>
            <Button variant="outline" size="sm" icon={<Download className="w-3.5 h-3.5" />} onClick={handleExport}>
              Export CSV
            </Button>
            <Button size="sm" icon={<Plus className="w-3.5 h-3.5" />} onClick={() => navigate('/training/records/new')}>
              New Training Record
            </Button>
          </div>
        }
      />

      <div className="p-3.5 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] flex flex-wrap items-center gap-3 text-xs">
        <input
          type="text"
          value={search}
          onChange={(e) => { setSearch(e.target.value); setPage(1); }}
          placeholder="Search engineer, Orbit ID, or LAM ID..."
          className="h-9 px-3 rounded-lg border border-[var(--color-border)] bg-[var(--color-surface-subtle,#F8F9FA)] flex-1 min-w-[200px]"
        />
        <select value={rag} onChange={(e) => { setRag(e.target.value); setPage(1); }} className="h-9 px-2.5 rounded-lg border border-[var(--color-border)] bg-white">
          <option value="ALL">All RAG</option>
          <option value="GREEN">GREEN (62–70)</option>
          <option value="AMBER">AMBER (55–61)</option>
          <option value="RED">RED (0–54)</option>
        </select>
        <select value={status} onChange={(e) => { setStatus(e.target.value); setPage(1); }} className="h-9 px-2.5 rounded-lg border border-[var(--color-border)] bg-white">
          <option value="ALL">All Assessment Status</option>
          <option value="DRAFT">DRAFT</option>
          <option value="SUBMITTED">SUBMITTED</option>
          <option value="RETURNED">RETURNED</option>
          <option value="APPROVED">APPROVED</option>
        </select>
        <select value={trainingStatus} onChange={(e) => { setTrainingStatus(e.target.value); setPage(1); }} className="h-9 px-2.5 rounded-lg border border-[var(--color-border)] bg-white">
          <option value="ALL">All Training Status</option>
          <option value="NOT_STARTED">NOT STARTED</option>
          <option value="SCHEDULED">SCHEDULED</option>
          <option value="IN_PROGRESS">IN PROGRESS</option>
          <option value="COMPLETED">COMPLETED</option>
          <option value="ON_HOLD">ON HOLD</option>
        </select>
      </div>

      <Table
        columns={columns}
        data={data?.items || []}
        isLoading={isLoading}
        isError={isError}
        onRetry={() => refetch()}
        onRowClick={(a) => navigate(`/training/assessments/${a.id}`)}
        sortKey={sortKey}
        sortDirection={sortDirection}
        onSortChange={(k, d) => { setSortKey(k); setSortDirection(d); setPage(1); }}
        hidePagination
        emptyTitle="No Shift Training Assessments"
        emptyDescription="Create a Shift Training record first to begin assessing engineers."
      />

      {data && data.total_pages > 1 && (
        <div className="flex items-center justify-between text-xs text-[var(--color-text-secondary)]">
          <span>Page {data.page} of {data.total_pages} ({data.total} total)</span>
          <div className="flex gap-2">
            <Button size="sm" variant="outline" disabled={page <= 1} onClick={() => setPage((p) => p - 1)}>Prev</Button>
            <Button size="sm" variant="outline" disabled={page >= data.total_pages} onClick={() => setPage((p) => p + 1)}>Next</Button>
          </div>
        </div>
      )}
    </div>
  );
};

