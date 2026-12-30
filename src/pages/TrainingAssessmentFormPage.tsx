import React, { useEffect, useMemo, useState } from 'react';
import { useNavigate, useParams, useSearchParams } from 'react-router-dom';
import { ArrowLeft, Save, Send } from 'lucide-react';
import { TRAINING_CRITERIA } from '../services/training';
import { useTrainingAssessment, useTrainingMutations, useTrainingRecord } from '../hooks/useTraining';
import { PageHeader } from '../components/layout/PageHeader';
import { Button } from '../components/forms/Button';
import { Modal } from '../components/forms/Modal';
import { PageDetailSkeleton } from '../components/common/LoadingSkeleton';
import { RagBadge } from '../components/training/TrainingBadges';

const previewRag = (total: number, allFilled: boolean): 'GREEN' | 'AMBER' | 'RED' | null => {
  if (!allFilled) return null;
  if (total >= 62) return 'GREEN';
  if (total >= 55) return 'AMBER';
  return 'RED';
};

export const TrainingAssessmentFormPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const [searchParams] = useSearchParams();
  const isNew = !id || id === 'new';
  const recordIdParam = searchParams.get('recordId') || '';
  const navigate = useNavigate();

  const { data: existing, isLoading } = useTrainingAssessment(isNew ? '' : id!);
  const effectiveRecordId = isNew ? recordIdParam : existing?.training_record_id || '';
  const { data: record } = useTrainingRecord(effectiveRecordId);
  const { createAssessment, updateAssessment, submitAssessment } = useTrainingMutations();

  const [assessmentDate, setAssessmentDate] = useState(() => new Date().toISOString().split('T')[0]);
  const [scores, setScores] = useState<Record<string, string>>({});
  const [analysisByEngineer, setAnalysisByEngineer] = useState('');
  const [strengths, setStrengths] = useState('');
  const [improvementAreas, setImprovementAreas] = useState('');
  const [recommendedActions, setRecommendedActions] = useState('');
  const [additionalRemarks, setAdditionalRemarks] = useState('');
  const [confirmSubmitOpen, setConfirmSubmitOpen] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (existing) {
      setAssessmentDate(existing.assessment_date);
      setAnalysisByEngineer(existing.analysis_by_engineer || '');
      setStrengths(existing.strengths || '');
      setImprovementAreas(existing.improvement_areas || '');
      setRecommendedActions(existing.recommended_actions || '');
      setAdditionalRemarks(existing.additional_remarks || '');
      const map: Record<string, string> = {};
      if (existing.safety_score != null) map.SAFETY = String(existing.safety_score);
      if (existing.learning_attitude_score != null) map.LEARNING_ATTITUDE = String(existing.learning_attitude_score);
      if (existing.ownership_score != null) map.OWNERSHIP = String(existing.ownership_score);
      if (existing.behaviour_score != null) map.BEHAVIOUR = String(existing.behaviour_score);
      if (existing.confidence_score != null) map.CONFIDENCE = String(existing.confidence_score);
      if (existing.mindset_score != null) map.MINDSET = String(existing.mindset_score);
      if (existing.communication_score != null) map.COMMUNICATION = String(existing.communication_score);
      if (Object.keys(map).length === 0) {
        existing.scores.forEach((s) => { map[s.criterion_key] = String(s.score); });
      }
      setScores(map);
    }
  }, [existing]);

  const { liveTotal, allFilled, liveRag } = useMemo(() => {
    let sum = 0;
    let filled = 0;
    TRAINING_CRITERIA.forEach((c) => {
      const raw = scores[c.key];
      if (raw !== undefined && raw !== '') {
        const num = Number(raw);
        if (Number.isFinite(num)) {
          sum += num;
          filled += 1;
        }
      }
    });
    const rounded = Math.round(sum * 100) / 100;
    const complete = filled === TRAINING_CRITERIA.length;
    return { liveTotal: rounded, allFilled: complete, liveRag: previewRag(rounded, complete) };
  }, [scores]);

  const buildScoreColumns = () => {
    const parseIntOrNull = (val?: string) => (val !== undefined && val !== '' ? Math.round(Number(val)) : null);
    return {
      safety_score: parseIntOrNull(scores.SAFETY),
      learning_attitude_score: parseIntOrNull(scores.LEARNING_ATTITUDE),
      ownership_score: parseIntOrNull(scores.OWNERSHIP),
      behaviour_score: parseIntOrNull(scores.BEHAVIOUR),
      confidence_score: parseIntOrNull(scores.CONFIDENCE),
      mindset_score: parseIntOrNull(scores.MINDSET),
      communication_score: parseIntOrNull(scores.COMMUNICATION),
    };
  };

  const saveDraft = async (): Promise<string | null> => {
    setError(null);
    const colScores = buildScoreColumns();
    for (const [k, v] of Object.entries(colScores)) {
      if (v !== null && (!Number.isInteger(v) || v < 0 || v > 10)) {
        setError(`Score for ${k} must be an integer between 0 and 10.`);
        return null;
      }
    }
    try {
      if (isNew) {
        if (!effectiveRecordId) {
          setError('Missing training record ID.');
          return null;
        }
        const created = await createAssessment.mutateAsync({
          training_record_id: effectiveRecordId,
          assessment_date: assessmentDate,
          ...colScores,
          analysis_by_engineer: analysisByEngineer,
          strengths,
          improvement_areas: improvementAreas,
          recommended_actions: recommendedActions,
          additional_remarks: additionalRemarks,
        });
        return created.id;
      }
      await updateAssessment.mutateAsync({
        id: id!,
        data: {
          assessment_date: assessmentDate,
          ...colScores,
          analysis_by_engineer: analysisByEngineer,
          strengths,
          improvement_areas: improvementAreas,
          recommended_actions: recommendedActions,
          additional_remarks: additionalRemarks,
        },
      });
      return id!;
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Failed to save assessment draft.');
      return null;
    }
  };

  const handleSaveDraftClick = async () => {
    const savedId = await saveDraft();
    if (savedId) navigate(`/training/assessments/${savedId}`);
  };

  const handleConfirmSubmit = async () => {
    if (!allFilled) {
      setError('All 7 criteria scores are required before submission.');
      setConfirmSubmitOpen(false);
      return;
    }
    const savedId = await saveDraft();
    if (!savedId) {
      setConfirmSubmitOpen(false);
      return;
    }
    try {
      await submitAssessment.mutateAsync(savedId);
      setConfirmSubmitOpen(false);
      navigate(`/training/assessments/${savedId}`);
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Failed to submit assessment.');
      setConfirmSubmitOpen(false);
    }
  };

  if (!isNew && isLoading) return <PageDetailSkeleton />;

  return (
    <div className="space-y-5">
      <Button variant="outline" size="sm" icon={<ArrowLeft className="w-4 h-4" />} onClick={() => navigate(-1)}>
        Back
      </Button>

      <PageHeader
        title={isNew ? 'New Shift Training Assessment' : `Edit Assessment (Rev ${existing?.revision_number ?? 1})`}
        subtitle={`${record?.engineer_name || existing?.engineer_name || 'Engineer'} • Orbit ID: ${record?.orbit_id || existing?.orbit_id || '—'} • LAM ID: ${record?.lam_id || existing?.lam_id || 'Pending'}`}
      />

      {error && <div className="p-3 rounded-lg bg-red-50 border border-red-200 text-xs text-[#BE1727]">{error}</div>}

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        <div className="lg:col-span-2 p-5 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-4">
          <div className="flex items-center justify-between text-xs pb-3 border-b border-[var(--color-border)]">
            <h3 className="text-sm font-semibold text-[var(--color-text-primary)]">Seven Assessment Criteria (0–10 each)</h3>
            <div>
              <label className="mr-2 text-[var(--color-text-secondary)]">Assessment Date:</label>
              <input type="date" value={assessmentDate} onChange={(e) => setAssessmentDate(e.target.value)} className="h-8 px-2 rounded-lg border border-[var(--color-border)]" />
            </div>
          </div>

          <div className="space-y-3">
            {TRAINING_CRITERIA.map((c) => (
              <div key={c.key} className="flex items-center justify-between gap-4 p-3 rounded-lg border border-[var(--color-border)] bg-[var(--color-surface-subtle,#F8F9FA)]">
                <div>
                  <p className="text-xs font-semibold text-[var(--color-text-primary)]">{c.label}</p>
                  <p className="text-[11px] text-[var(--color-text-secondary)]">Max score: 10</p>
                </div>
                <input
                  type="number"
                  min={0}
                  max={10}
                  step={1}
                  value={scores[c.key] ?? ''}
                  onChange={(e) => setScores((prev) => ({ ...prev, [c.key]: e.target.value }))}
                  placeholder="0–10"
                  className="w-24 h-9 px-3 text-sm font-semibold text-right rounded-lg border border-[var(--color-border)] bg-white tabular-nums"
                />
              </div>
            ))}
          </div>
        </div>

        {/* Live Read-Only Summary (Backend recalculates authoritatively) */}
        <div className="p-5 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-4 h-fit">
          <h3 className="text-sm font-semibold text-[var(--color-text-primary)]">Live Score Preview</h3>
          <div className="p-4 rounded-xl bg-[var(--color-surface-subtle,#F8F9FA)] border border-[var(--color-border)] text-center space-y-2">
            <p className="text-xs text-[var(--color-text-secondary)]">Calculated Total (Read-Only)</p>
            <p className="text-3xl font-semibold text-[var(--color-text-primary)] tabular-nums">{liveTotal} / 70</p>
            <div className="pt-1">
              {liveRag ? <RagBadge rag={liveRag} /> : <span className="text-xs text-[var(--color-text-secondary)]">Enter all 7 scores for RAG</span>}
            </div>
          </div>
          <div className="text-[11px] text-[var(--color-text-secondary)] space-y-1">
            <p>• <strong>GREEN:</strong> 62–70</p>
            <p>• <strong>AMBER:</strong> 55–61</p>
            <p>• <strong>RED:</strong> 0–54</p>
            <p className="pt-1 italic">Final total and RAG are independently calculated by the backend.</p>
          </div>
          <div className="flex flex-col gap-2 pt-2">
            <Button variant="outline" size="sm" icon={<Save className="w-3.5 h-3.5" />} onClick={handleSaveDraftClick} loading={createAssessment.isPending || updateAssessment.isPending}>
              Save Draft
            </Button>
            <Button size="sm" icon={<Send className="w-3.5 h-3.5" />} disabled={!allFilled} onClick={() => setConfirmSubmitOpen(true)}>
              Submit Assessment
            </Button>
          </div>
        </div>
      </div>

      {/* Written Assessment */}
      <div className="p-5 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-4 text-xs">
        <h3 className="text-sm font-semibold text-[var(--color-text-primary)]">Written Assessment</h3>
        <div>
          <label className="block font-medium text-[var(--color-text-secondary)] mb-1">Analysis by engineer</label>
          <textarea rows={3} value={analysisByEngineer} onChange={(e) => setAnalysisByEngineer(e.target.value)} className="w-full p-3 rounded-lg border border-[var(--color-border)]" />
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label className="block font-medium text-[var(--color-text-secondary)] mb-1">Strengths Observed</label>
            <textarea rows={3} value={strengths} onChange={(e) => setStrengths(e.target.value)} className="w-full p-3 rounded-lg border border-[var(--color-border)]" />
          </div>
          <div>
            <label className="block font-medium text-[var(--color-text-secondary)] mb-1">Areas Requiring Improvement</label>
            <textarea rows={3} value={improvementAreas} onChange={(e) => setImprovementAreas(e.target.value)} className="w-full p-3 rounded-lg border border-[var(--color-border)]" />
          </div>
          <div>
            <label className="block font-medium text-[var(--color-text-secondary)] mb-1">Recommended Actions</label>
            <textarea rows={3} value={recommendedActions} onChange={(e) => setRecommendedActions(e.target.value)} className="w-full p-3 rounded-lg border border-[var(--color-border)]" />
          </div>
          <div>
            <label className="block font-medium text-[var(--color-text-secondary)] mb-1">Additional Remarks</label>
            <textarea rows={3} value={additionalRemarks} onChange={(e) => setAdditionalRemarks(e.target.value)} className="w-full p-3 rounded-lg border border-[var(--color-border)]" />
          </div>
        </div>
      </div>

      <Modal isOpen={confirmSubmitOpen} onClose={() => setConfirmSubmitOpen(false)} title="Confirm Assessment Submission">
        <div className="space-y-4 text-xs">
          <p className="text-[var(--color-text-primary)]">
            Submit this shift training assessment with preview score <strong>{liveTotal}/70</strong> ({liveRag}) for management review? Submitted assessments cannot be silently overwritten.
          </p>
          <div className="flex justify-end gap-2">
            <Button variant="outline" size="sm" onClick={() => setConfirmSubmitOpen(false)}>Cancel</Button>
            <Button size="sm" loading={submitAssessment.isPending} onClick={handleConfirmSubmit}>Confirm Submit</Button>
          </div>
        </div>
      </Modal>
    </div>
  );
};

