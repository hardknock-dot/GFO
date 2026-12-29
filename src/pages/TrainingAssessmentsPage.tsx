import React, { useState } from 'react';
import { useNavigate, useSearchParams } from 'react-router-dom';
import { Download, Plus, Eye, ArrowLeft, Layers, ClipboardCheck, Trash2 } from 'lucide-react';
import { useTrainingAssessments, useTrainingMutations, useTrainingRecords } from '../hooks/useTraining';
import { useCompany } from '../context/CompanyContext';
import { exportTrainingAssessmentsCsv } from '../services/training';
import type { TrainingAssessment, TrainingRecord } from '../services/training';
import { PageHeader } from '../components/layout/PageHeader';
import { Button } from '../components/forms/Button';
import { Modal } from '../components/forms/Modal';
import { Table } from '../components/common/Table';
import type { Column } from '../components/common/Table';
import { AssessmentStatusBadge, RagBadge, TrainingStatusBadge } from '../components/training/TrainingBadges';

type PageTab = 'records' | 'assessments';

export const TrainingAssessmentsPage: React.FC = () => {
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  const { currentCompany } = useCompany();

  const hasAssessmentFilter = Boolean(searchParams.get('rag') || searchParams.get('status'));
  const [activeTab, setActiveTab] = useState<PageTab>(hasAssessmentFilter ? 'assessments' : 'records');

  const [search, setSearch] = useState('');
  const [rag, setRag] = useState(searchParams.get('rag') || 'ALL');
  const [status, setStatus] = useState(searchParams.get('status') || 'ALL');
  const [trainingStatus, setTrainingStatus] = useState('ALL');
  const [sortKey, setSortKey] = useState<string | null>('assessment_date');
  const [sortDirection, setSortDirection] = useState<'asc' | 'desc'>('desc');
  const [recordsPage, setRecordsPage] = useState(1);
  const [page, setPage] = useState(1);
  const [deleteTarget, setDeleteTarget] = useState<TrainingAssessment | null>(null);
  const [deleteRecordTarget, setDeleteRecordTarget] = useState<TrainingRecord | null>(null);
  const { deleteAssessment, deleteRecord } = useTrainingMutations();

  const {
    data: recordsData,
    isLoading: recordsLoading,
    isError: recordsError,
    refetch: refetchRecords,
  } = useTrainingRecords({
    search: search.trim() || undefined,
    training_status: trainingStatus !== 'ALL' ? trainingStatus : undefined,
    page: recordsPage,
    page_size: 20,
  });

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

  const recordColumns: Column<TrainingRecord>[] = [
    { key: 'engineer_name', header: 'Engineer Name', render: (r) => <span className="font-semibold">{r.engineer_name || '—'}</span> },
    { key: 'orbit_id', header: 'Orbit ID', render: (r) => <span className="font-mono text-xs">{r.orbit_id || '—'}</span> },
    { key: 'lam_id', header: 'LAM ID', render: (r) => <span className="font-mono text-xs">{r.lam_id || '—'}</span> },
    { key: 'company_name', header: 'Company', render: (r) => <span>{r.company_name || '—'}</span> },
    { key: 'program_name', header: 'Program', render: (r) => <span>{r.program_name || 'Shift Training'}</span> },
    { key: 'trainer_name', header: 'Assigned Trainer', render: (r) => <span>{r.trainer_name || '—'}</span> },
    { key: 'training_status', header: 'Training Status', render: (r) => <TrainingStatusBadge status={r.training_status} /> },
    { key: 'start_date', header: 'Start Date', render: (r) => <span className="tabular-nums">{r.start_date || '—'}</span> },
    { key: 'sessions_count', header: 'Sessions', align: 'center', render: (r) => <span className="tabular-nums font-medium">{r.sessions_count ?? 0}</span> },
    {
      key: 'actions',
      header: 'Actions',
      align: 'right',
      render: (r) => (
        <div className="inline-flex items-center gap-1.5">
          <Button
            size="sm"
            variant="outline"
            icon={<Eye className="w-3.5 h-3.5" />}
            onClick={(e) => { e.stopPropagation(); navigate(`/training/records/${r.id}`); }}
          >
            Open
          </Button>
          <Button
            size="sm"
            icon={<Plus className="w-3.5 h-3.5" />}
            onClick={(e) => { e.stopPropagation(); navigate(`/training/assessments/new?recordId=${r.id}`); }}
          >
            Assess
          </Button>
          <Button
            size="sm"
            variant="outline"
            className="text-[#BE1727] border-red-200 hover:bg-red-50"
            icon={<Trash2 className="w-3.5 h-3.5" />}
            onClick={(e) => { e.stopPropagation(); setDeleteRecordTarget(r); }}
          >
            Delete
          </Button>
        </div>
      ),
    },
  ];

  const assessmentColumns: Column<TrainingAssessment>[] = [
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
        <div className="inline-flex items-center gap-1.5">
          <Button size="sm" variant="outline" icon={<Eye className="w-3.5 h-3.5" />} onClick={(e) => { e.stopPropagation(); navigate(`/training/assessments/${a.id}`); }}>
            View
          </Button>
          <Button
            size="sm"
            variant="outline"
            className="text-[#BE1727] border-red-200 hover:bg-red-50"
            icon={<Trash2 className="w-3.5 h-3.5" />}
            onClick={(e) => { e.stopPropagation(); setDeleteTarget(a); }}
          >
            Delete
          </Button>
        </div>
      ),
    },
  ];

  return (
    <div className="space-y-4">
      <PageHeader
        title="Shift Training Assessments"
        subtitle="Manage engineer shift training records and independent 7-criterion assessments."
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

      {/* Tab Switcher */}
      <div className="border-b border-[var(--color-border)] flex items-center gap-1">
        <button
          type="button"
          onClick={() => setActiveTab('records')}
          className={`inline-flex items-center gap-2 px-4 py-2.5 text-xs font-semibold border-b-2 transition-colors ${
            activeTab === 'records'
              ? 'border-[#BE1727] text-[#BE1727] bg-[#F9EDEE]/40'
              : 'border-transparent text-[#737D83] hover:text-[#27343A] hover:bg-slate-50'
          }`}
        >
          <Layers className="w-3.5 h-3.5" />
          <span>Training Records</span>
          <span className={`px-1.5 py-0.5 rounded-full text-[10px] tabular-nums ${activeTab === 'records' ? 'bg-[#BE1727]/15 text-[#BE1727]' : 'bg-slate-100 text-[#737D83]'}`}>
            {recordsData?.total ?? 0}
          </span>
        </button>
        <button
          type="button"
          onClick={() => setActiveTab('assessments')}
          className={`inline-flex items-center gap-2 px-4 py-2.5 text-xs font-semibold border-b-2 transition-colors ${
            activeTab === 'assessments'
              ? 'border-[#BE1727] text-[#BE1727] bg-[#F9EDEE]/40'
              : 'border-transparent text-[#737D83] hover:text-[#27343A] hover:bg-slate-50'
          }`}
        >
          <ClipboardCheck className="w-3.5 h-3.5" />
          <span>Assessments</span>
          <span className={`px-1.5 py-0.5 rounded-full text-[10px] tabular-nums ${activeTab === 'assessments' ? 'bg-[#BE1727]/15 text-[#BE1727]' : 'bg-slate-100 text-[#737D83]'}`}>
            {data?.total ?? 0}
          </span>
        </button>
      </div>

      {/* Filters */}
      <div className="p-3.5 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] flex flex-wrap items-center gap-3 text-xs">
        <input
          type="text"
          value={search}
          onChange={(e) => {
            setSearch(e.target.value);
            setRecordsPage(1);
            setPage(1);
          }}
          placeholder="Search engineer, Orbit ID, or LAM ID..."
          className="h-9 px-3 rounded-lg border border-[var(--color-border)] bg-[var(--color-surface-subtle,#F8F9FA)] flex-1 min-w-[200px]"
        />
        {activeTab === 'assessments' && (
          <>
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
          </>
        )}
        <select
          value={trainingStatus}
          onChange={(e) => {
            setTrainingStatus(e.target.value);
            setRecordsPage(1);
            setPage(1);
          }}
          className="h-9 px-2.5 rounded-lg border border-[var(--color-border)] bg-white"
        >
          <option value="ALL">All Training Status</option>
          <option value="NOT_STARTED">NOT STARTED</option>
          <option value="SCHEDULED">SCHEDULED</option>
          <option value="IN_PROGRESS">IN PROGRESS</option>
          <option value="COMPLETED">COMPLETED</option>
          <option value="ON_HOLD">ON HOLD</option>
        </select>
      </div>

      {activeTab === 'records' ? (
        <>
          <Table
            columns={recordColumns}
            data={recordsData?.items || []}
            isLoading={recordsLoading}
            isError={recordsError}
            onRetry={() => refetchRecords()}
            onRowClick={(r) => navigate(`/training/records/${r.id}`)}
            hidePagination
            emptyTitle="No Training Records Found"
            emptyDescription="Click 'New Training Record' to create a Shift Training record for an engineer."
          />

          {recordsData && recordsData.total_pages > 1 && (
            <div className="flex items-center justify-between text-xs text-[var(--color-text-secondary)]">
              <span>Page {recordsData.page} of {recordsData.total_pages} ({recordsData.total} total)</span>
              <div className="flex gap-2">
                <Button size="sm" variant="outline" disabled={recordsPage <= 1} onClick={() => setRecordsPage((p) => p - 1)}>Prev</Button>
                <Button size="sm" variant="outline" disabled={recordsPage >= recordsData.total_pages} onClick={() => setRecordsPage((p) => p + 1)}>Next</Button>
              </div>
            </div>
          )}
        </>
      ) : (
        <>
          <Table
            columns={assessmentColumns}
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
            emptyDescription="Open a Training Record and click 'Assess' to create an independent evaluation."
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
        </>
      )}

      <Modal
        isOpen={Boolean(deleteTarget)}
        onClose={() => setDeleteTarget(null)}
        title="Delete Assessment"
      >
        <div className="space-y-4 text-xs">
          <p className="text-[#27343A]">
            Are you sure you want to permanently delete the assessment for{' '}
            <strong>{deleteTarget?.engineer_name || 'this engineer'}</strong> (Rev{' '}
            {deleteTarget?.revision_number}, {deleteTarget?.assessment_date})? This action cannot be undone.
          </p>
          <div className="flex justify-end gap-2">
            <Button variant="outline" size="sm" onClick={() => setDeleteTarget(null)}>Cancel</Button>
            <Button
              size="sm"
              loading={deleteAssessment.isPending}
              onClick={async () => {
                if (!deleteTarget) return;
                await deleteAssessment.mutateAsync(deleteTarget.id);
                setDeleteTarget(null);
              }}
            >
              Confirm Delete
            </Button>
          </div>
        </div>
      </Modal>

      <Modal
        isOpen={Boolean(deleteRecordTarget)}
        onClose={() => setDeleteRecordTarget(null)}
        title="Delete Training Record"
      >
        <div className="space-y-4 text-xs">
          <p className="text-[#27343A]">
            Permanently delete the training record for{' '}
            <strong>{deleteRecordTarget?.engineer_name || 'this engineer'}</strong>?
            {deleteRecordTarget && (deleteRecordTarget.sessions_count || 0) > 0
              ? ` This will also remove ${deleteRecordTarget.sessions_count} logged session(s) and any linked assessments.`
              : ' Any linked assessments will also be removed.'}{' '}
            This action cannot be undone.
          </p>
          <div className="flex justify-end gap-2">
            <Button variant="outline" size="sm" onClick={() => setDeleteRecordTarget(null)}>Cancel</Button>
            <Button
              size="sm"
              loading={deleteRecord.isPending}
              onClick={async () => {
                if (!deleteRecordTarget) return;
                await deleteRecord.mutateAsync(deleteRecordTarget.id);
                setDeleteRecordTarget(null);
              }}
            >
              Confirm Delete
            </Button>
          </div>
        </div>
      </Modal>
    </div>
  );
};

