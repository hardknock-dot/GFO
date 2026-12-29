import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Plus, ClipboardCheck, Eye } from 'lucide-react';
import { useEngineerTrainingSummary } from '../../hooks/useTraining';
import { Button } from '../forms/Button';
import { CardSkeleton } from '../common/LoadingSkeleton';
import { AssessmentStatusBadge, RagBadge, TrainingStatusBadge } from './TrainingBadges';

export const EngineerTrainingTab: React.FC<{ engineerId: string }> = ({ engineerId }) => {
  const navigate = useNavigate();
  const { data, isLoading, isError } = useEngineerTrainingSummary(engineerId, !!engineerId);

  if (isLoading) return <CardSkeleton />;
  if (isError) {
    return (
      <div className="p-4 rounded-xl border border-red-200 bg-red-50 text-xs text-[#BE1727]">
        Unable to load training &amp; assessment data.
      </div>
    );
  }

  const latest = data?.latest_approved_assessment;
  const records = data?.training_records || [];
  const assessments = data?.assessments || [];

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h3 className="text-sm font-semibold text-[var(--color-text-primary)]">
          Training &amp; Assessment (Management Only)
        </h3>
        <Button size="sm" icon={<Plus className="w-3.5 h-3.5" />} onClick={() => navigate('/training/records/new')}>
          New Training Record
        </Button>
      </div>

      {/* Latest Approved Assessment */}
      {latest ? (
        <div className="p-4 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-3 text-xs">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-2">
              <span className="font-semibold text-sm">Latest Approved Assessment</span>
              <RagBadge rag={latest.rag_classification} />
            </div>
            <Button size="sm" variant="outline" icon={<Eye className="w-3.5 h-3.5" />} onClick={() => navigate(`/training/assessments/${latest.id}`)}>
              View Details
            </Button>
          </div>
          <p className="text-[var(--color-text-secondary)]">
            Total Score: <strong className="text-[var(--color-text-primary)] tabular-nums">{latest.total_score}/70</strong> • Assessed {latest.assessment_date} • Trainer: {latest.assessor_name || '—'}
          </p>
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
            {latest.scores.map((s) => (
              <div key={s.criterion_key} className="p-2 rounded-lg border border-[var(--color-border)] bg-[var(--color-surface-subtle,#F8F9FA)] flex justify-between">
                <span className="truncate">{s.criterion_label || s.criterion_key}</span>
                <span className="font-semibold tabular-nums ml-1">{s.score}</span>
              </div>
            ))}
          </div>
          {latest.analysis_by_engineer && (
            <p className="text-[var(--color-text-primary)] pt-1">
              <strong>Analysis by engineer:</strong> {latest.analysis_by_engineer}
            </p>
          )}
        </div>
      ) : (
        <div className="p-4 bg-white border border-[var(--color-border)] rounded-xl text-xs text-[var(--color-text-secondary)]">
          No approved shift training assessment recorded yet.
        </div>
      )}

      {/* Training Records */}
      <div className="p-4 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-2.5 text-xs">
        <h4 className="font-semibold text-[var(--color-text-primary)]">Shift Training Records ({records.length})</h4>
        {records.length === 0 ? (
          <p className="text-[var(--color-text-secondary)]">No training records linked to this engineer.</p>
        ) : (
          <div className="divide-y divide-[var(--color-border)]">
            {records.map((r) => (
              <div key={r.id} className="py-2.5 flex flex-wrap items-center justify-between gap-2">
                <div>
                  <div className="flex items-center gap-2">
                    <span className="font-semibold">{r.program_name || 'Shift Training'}</span>
                    <TrainingStatusBadge status={r.training_status} />
                  </div>
                  <p className="text-[var(--color-text-secondary)] mt-0.5 tabular-nums">
                    Start: {r.start_date || '—'} • Completion: {r.completion_date || '—'} • Laptop: {r.laptop_issue_date || '—'} • Sessions: {r.sessions_count}
                  </p>
                </div>
                <div className="flex gap-2">
                  <Button size="sm" variant="outline" onClick={() => navigate(`/training/records/${r.id}`)}>Manage Sessions</Button>
                  <Button size="sm" icon={<ClipboardCheck className="w-3.5 h-3.5" />} onClick={() => navigate(`/training/assessments/new?recordId=${r.id}`)}>Assess</Button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Assessment History */}
      {assessments.length > 0 && (
        <div className="p-4 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-2 text-xs">
          <h4 className="font-semibold text-[var(--color-text-primary)]">Assessment History ({assessments.length})</h4>
          <div className="overflow-x-auto">
            <table className="w-full text-xs">
              <thead>
                <tr className="border-b border-[var(--color-border)] text-[var(--color-text-secondary)] text-left">
                  <th className="py-2 pr-3 font-medium">Assessment Date</th>
                  <th className="py-2 pr-3 font-medium">Assessor</th>
                  <th className="py-2 pr-3 font-medium">Total Score</th>
                  <th className="py-2 pr-3 font-medium">RAG</th>
                  <th className="py-2 pr-3 font-medium">Status</th>
                  <th className="py-2 font-medium text-right">Action</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[var(--color-border)]">
                {assessments.map((a) => (
                  <tr key={a.id} className="hover:bg-[var(--color-surface-subtle,#F8F9FA)]">
                    <td className="py-2.5 pr-3 tabular-nums">{a.assessment_date}</td>
                    <td className="py-2.5 pr-3 text-[var(--color-text-secondary)]">{a.assessor_name || '—'}</td>
                    <td className="py-2.5 pr-3 font-semibold tabular-nums">{a.total_score != null ? `${a.total_score}/70` : 'Draft'}</td>
                    <td className="py-2.5 pr-3"><RagBadge rag={a.rag_classification} /></td>
                    <td className="py-2.5 pr-3"><AssessmentStatusBadge status={a.assessment_status} /></td>
                    <td className="py-2.5 text-right">
                      <Button size="sm" variant="outline" icon={<Eye className="w-3.5 h-3.5" />} onClick={() => navigate(`/training/assessments/${a.id}`)}>
                        View Details
                      </Button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  );
};

