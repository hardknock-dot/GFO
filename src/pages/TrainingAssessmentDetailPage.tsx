import React, { useState } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import { ArrowLeft, CheckCircle2, Edit2, RotateCcw, Send, History, Trash2 } from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { useTrainingAssessment, useTrainingMutations, useTrainingRecord } from '../hooks/useTraining';
import { PageHeader } from '../components/layout/PageHeader';
import { Button } from '../components/forms/Button';
import { Modal } from '../components/forms/Modal';
import { PageDetailSkeleton } from '../components/common/LoadingSkeleton';
import { ErrorState } from '../components/common/ErrorState';
import { AssessmentStatusBadge, RagBadge, TrainingStatusBadge } from '../components/training/TrainingBadges';

export const TrainingAssessmentDetailPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const { user } = useAuth();
  const canApprove = !!user && ['Main Admin', 'Global Admin', 'Manager', 'Company Admin'].includes(user.role);

  const { data: a, isLoading, isError, refetch } = useTrainingAssessment(id || '');
  const { data: record } = useTrainingRecord(a?.training_record_id || '');
  const { submitAssessment, approveAssessment, returnAssessment, deleteAssessment } = useTrainingMutations();

  const [returnOpen, setReturnOpen] = useState(false);
  const [returnReason, setReturnReason] = useState('');
  const [deleteOpen, setDeleteOpen] = useState(false);
  const [error, setError] = useState<string | null>(null);

  if (isLoading) return <PageDetailSkeleton />;
  if (isError || !a) {
    return <ErrorState title="Assessment Not Found" message="Unable to load assessment details." onRetry={() => refetch()} />;
  }

  const handleReturn = async () => {
    if (returnReason.trim().length < 3) {
      setError('A reason is required to return an assessment for correction.');
      return;
    }
    setError(null);
    try {
      await returnAssessment.mutateAsync({ id: a.id, reason: returnReason.trim() });
      setReturnOpen(false);
      setReturnReason('');
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Failed to return assessment.');
    }
  };

  return (
    <div className="space-y-5">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <Button variant="outline" size="sm" icon={<ArrowLeft className="w-4 h-4" />} onClick={() => navigate('/training/assessments')}>
          Back to Assessments
        </Button>
        <div className="flex flex-wrap items-center gap-2">
          {(a.assessment_status === 'DRAFT' || a.assessment_status === 'RETURNED') && (
            <>
              <Button variant="outline" size="sm" icon={<Edit2 className="w-3.5 h-3.5" />} onClick={() => navigate(`/training/assessments/${a.id}/edit`)}>
                Edit Draft
              </Button>
              <Button size="sm" icon={<Send className="w-3.5 h-3.5" />} loading={submitAssessment.isPending} onClick={() => submitAssessment.mutate(a.id)}>
                Submit
              </Button>
            </>
          )}
          {canApprove && a.assessment_status === 'SUBMITTED' && (
            <>
              <Button variant="outline" size="sm" icon={<RotateCcw className="w-3.5 h-3.5" />} onClick={() => setReturnOpen(true)}>
                Return for Correction
              </Button>
              <Button size="sm" icon={<CheckCircle2 className="w-3.5 h-3.5" />} loading={approveAssessment.isPending} onClick={() => approveAssessment.mutate({ id: a.id })}>
                Approve Assessment
              </Button>
            </>
          )}
          <Button
            variant="outline"
            size="sm"
            className="text-[#BE1727] border-red-200 hover:bg-red-50"
            icon={<Trash2 className="w-3.5 h-3.5" />}
            onClick={() => setDeleteOpen(true)}
          >
            Delete
          </Button>
        </div>
      </div>

      <PageHeader
        title={`Shift Assessment: ${a.engineer_name || 'Engineer'}`}
        subtitle={`Rev ${a.revision_number} • Assessed ${a.assessment_date} • Trainer: ${a.assessor_name || '—'}`}
        actions={
          <div className="flex items-center gap-2">
            <RagBadge rag={a.rag_classification} />
            <AssessmentStatusBadge status={a.assessment_status} />
          </div>
        }
      />

      {error && <div className="p-3 rounded-lg bg-red-50 border border-red-200 text-xs text-[#BE1727]">{error}</div>}
      {a.assessment_status === 'RETURNED' && a.return_reason && (
        <div className="p-3.5 rounded-xl bg-amber-50 border border-amber-200 text-xs text-amber-900">
          <strong>Returned for Correction:</strong> {a.return_reason}
        </div>
      )}

      {/* Engineer & Score Summary */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        <div className="lg:col-span-2 p-5 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-4">
          <div className="flex items-center justify-between pb-3 border-b border-[var(--color-border)]">
            <h3 className="text-sm font-semibold">Seven Assessment Criteria</h3>
            <span className="text-sm font-semibold tabular-nums">Total: {a.total_score != null ? `${a.total_score}/70` : '—'}</span>
          </div>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
            {a.scores.map((s) => (
              <div key={s.criterion_key} className="p-3 rounded-lg border border-[var(--color-border)] bg-[var(--color-surface-subtle,#F8F9FA)] flex items-center justify-between">
                <span className="font-medium text-[var(--color-text-primary)]">{s.criterion_label || s.criterion_key}</span>
                <span className="font-semibold tabular-nums">{s.score} / 10</span>
              </div>
            ))}
          </div>
        </div>

        <div className="p-5 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-2.5 text-xs">
          <h3 className="text-sm font-semibold pb-2 border-b border-[var(--color-border)]">Engineer &amp; Training Info</h3>
          <p><span className="text-[var(--color-text-secondary)]">Orbit ID:</span> <span className="font-mono font-medium">{a.orbit_id || '—'}</span></p>
          <p><span className="text-[var(--color-text-secondary)]">LAM ID:</span> <span className="font-mono font-medium">{a.lam_id || '—'}</span></p>
          <p><span className="text-[var(--color-text-secondary)]">Company:</span> {a.company_name || '—'}</p>
          <p className="flex items-center gap-2"><span className="text-[var(--color-text-secondary)]">Training Status:</span> <TrainingStatusBadge status={a.training_status} /></p>
          <p><span className="text-[var(--color-text-secondary)]">Start Date:</span> {a.training_start_date || '—'}</p>
          <p><span className="text-[var(--color-text-secondary)]">Completion Date:</span> {a.training_completion_date || '—'}</p>
          <p><span className="text-[var(--color-text-secondary)]">Laptop Issue Date:</span> {a.laptop_issue_date || '—'}</p>
          {a.approved_by_name && <p><span className="text-[var(--color-text-secondary)]">Approved By:</span> {a.approved_by_name}</p>}
        </div>
      </div>

      {/* Written Feedback */}
      <div className="p-5 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-3 text-xs">
        <h3 className="text-sm font-semibold">Written Assessment</h3>
        <div><p className="font-semibold text-[var(--color-text-secondary)]">Analysis by engineer</p><p className="mt-1 whitespace-pre-wrap">{a.analysis_by_engineer || '—'}</p></div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 pt-2">
          <div><p className="font-semibold text-[var(--color-text-secondary)]">Strengths Observed</p><p className="mt-1 whitespace-pre-wrap">{a.strengths || '—'}</p></div>
          <div><p className="font-semibold text-[var(--color-text-secondary)]">Areas Requiring Improvement</p><p className="mt-1 whitespace-pre-wrap">{a.improvement_areas || '—'}</p></div>
          <div><p className="font-semibold text-[var(--color-text-secondary)]">Recommended Actions</p><p className="mt-1 whitespace-pre-wrap">{a.recommended_actions || '—'}</p></div>
          <div><p className="font-semibold text-[var(--color-text-secondary)]">Additional Remarks</p><p className="mt-1 whitespace-pre-wrap">{a.additional_remarks || '—'}</p></div>
        </div>
      </div>

      {/* Training Timeline */}
      {record && record.sessions.length > 0 && (
        <div className="p-5 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-3 text-xs">
          <h3 className="text-sm font-semibold">Training Sessions Timeline</h3>
          <div className="space-y-2">
            {record.sessions.map((s) => (
              <div key={s.id} className="p-2.5 rounded-lg border border-[var(--color-border)] bg-[var(--color-surface-subtle,#F8F9FA)] flex items-center justify-between">
                <span><strong>{s.topic}</strong> ({s.training_stage})</span>
                <span className="tabular-nums text-[var(--color-text-secondary)]">{s.session_date}{s.duration ? ` • ${s.duration}` : ''}</span>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Assessment History */}
      <div className="p-5 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-3 text-xs">
        <h3 className="text-sm font-semibold flex items-center gap-2"><History className="w-4 h-4" /> Assessment History</h3>
        {(a.history || []).length === 0 ? (
          <p className="text-[var(--color-text-secondary)]">No history entries.</p>
        ) : (
          <div className="divide-y divide-[var(--color-border)]">
            {a.history.map((h) => (
              <div key={h.id} className="py-2 flex items-center justify-between gap-2">
                <div>
                  <span className="font-semibold">{h.action}</span>
                  {h.performed_by_name && <span className="text-[var(--color-text-secondary)]"> by {h.performed_by_name}</span>}
                  {h.reason && <p className="text-[var(--color-text-secondary)] mt-0.5">Reason: {h.reason}</p>}
                </div>
                <span className="text-[var(--color-text-secondary)] tabular-nums shrink-0">{new Date(h.created_at).toLocaleString()}</span>
              </div>
            ))}
          </div>
        )}
      </div>

      <Modal isOpen={returnOpen} onClose={() => setReturnOpen(false)} title="Return Assessment for Correction">
        <div className="space-y-4 text-xs">
          <textarea
            rows={4}
            value={returnReason}
            onChange={(e) => setReturnReason(e.target.value)}
            placeholder="Provide a mandatory reason explaining what needs correction..."
            className="w-full p-3 rounded-lg border border-[var(--color-border)]"
          />
          <div className="flex justify-end gap-2">
            <Button variant="outline" size="sm" onClick={() => setReturnOpen(false)}>Cancel</Button>
            <Button size="sm" loading={returnAssessment.isPending} onClick={handleReturn}>Return Assessment</Button>
          </div>
        </div>
      </Modal>

      <Modal isOpen={deleteOpen} onClose={() => setDeleteOpen(false)} title="Delete Assessment">
        <div className="space-y-4 text-xs">
          <p className="text-[#27343A]">
            Permanently delete assessment Rev <strong>{a.revision_number}</strong> for{' '}
            <strong>{a.engineer_name || 'this engineer'}</strong>? This action cannot be undone.
          </p>
          <div className="flex justify-end gap-2">
            <Button variant="outline" size="sm" onClick={() => setDeleteOpen(false)}>Cancel</Button>
            <Button
              size="sm"
              loading={deleteAssessment.isPending}
              onClick={async () => {
                try {
                  await deleteAssessment.mutateAsync(a.id);
                  setDeleteOpen(false);
                  navigate('/training/assessments');
                } catch (err: any) {
                  setError(err?.response?.data?.detail || 'Failed to delete assessment.');
                  setDeleteOpen(false);
                }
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

