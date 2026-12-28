import React, { useEffect, useState } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import { ArrowLeft, Plus, CheckCircle2, ClipboardCheck, Calendar } from 'lucide-react';
import { useEngineers } from '../hooks/useEngineers';
import { useTrainingMutations, useTrainingRecord } from '../hooks/useTraining';
import type { TrainingStage, TrainingStatus } from '../services/training';
import { PageHeader } from '../components/layout/PageHeader';
import { Button } from '../components/forms/Button';
import { CardSkeleton } from '../components/common/LoadingSkeleton';
import { TrainingStatusBadge } from '../components/training/TrainingBadges';

export const TrainingRecordFormPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const isNew = !id || id === 'new';
  const navigate = useNavigate();

  const { data: existing, isLoading } = useTrainingRecord(isNew ? '' : id!);
  const { data: engineersRes } = useEngineers({ pageSize: 1000 });
  const engineers = engineersRes?.data || [];
  const { createRecord, updateRecord, completeRecord, addSession } = useTrainingMutations();

  const [engineerId, setEngineerId] = useState('');
  const [trainingStatus, setTrainingStatus] = useState<TrainingStatus>('NOT_STARTED');
  const [startDate, setStartDate] = useState('');
  const [completionDate, setCompletionDate] = useState('');
  const [laptopIssueDate, setLaptopIssueDate] = useState('');
  const [remarks, setRemarks] = useState('');
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState<string | null>(null);

  // Add Session state
  const [sessionDate, setSessionDate] = useState(() => new Date().toISOString().split('T')[0]);
  const [sessionStage, setSessionStage] = useState<TrainingStage>('PRE_LAPTOP');
  const [sessionTopic, setSessionTopic] = useState('');
  const [sessionDuration, setSessionDuration] = useState('');
  const [sessionRemarks, setSessionRemarks] = useState('');

  useEffect(() => {
    if (existing) {
      setEngineerId(existing.engineer_id);
      setTrainingStatus(existing.training_status);
      setStartDate(existing.start_date || '');
      setCompletionDate(existing.completion_date || '');
      setLaptopIssueDate(existing.laptop_issue_date || '');
      setRemarks(existing.remarks || '');
    }
  }, [existing]);

  const handleSaveRecord = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setSuccess(null);
    try {
      if (isNew) {
        if (!engineerId) {
          setError('Please select an existing engineer.');
          return;
        }
        const created = await createRecord.mutateAsync({
          engineer_id: engineerId,
          training_status: trainingStatus,
          start_date: startDate || undefined,
          completion_date: completionDate || undefined,
          laptop_issue_date: laptopIssueDate || undefined,
          remarks: remarks || undefined,
        });
        navigate(`/training/records/${created.id}`);
      } else {
        await updateRecord.mutateAsync({
          id: id!,
          data: {
            training_status: trainingStatus,
            start_date: startDate || null,
            completion_date: completionDate || null,
            laptop_issue_date: laptopIssueDate || null,
            remarks: remarks || null,
          },
        });
        setSuccess('Training record updated.');
      }
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Failed to save training record.');
    }
  };

  const handleComplete = async () => {
    if (isNew || !id) return;
    setError(null);
    try {
      await completeRecord.mutateAsync({
        id,
        data: { completion_date: completionDate || new Date().toISOString().split('T')[0], remarks: remarks || undefined },
      });
      setSuccess('Training marked COMPLETED (assessment remains independent).');
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Failed to complete training.');
    }
  };

  const handleAddSession = async (e: React.FormEvent) => {
    e.preventDefault();
    if (isNew || !id || !sessionTopic.trim()) return;
    setError(null);
    try {
      await addSession.mutateAsync({
        recordId: id,
        data: {
          session_date: sessionDate,
          training_stage: sessionStage,
          topic: sessionTopic.trim(),
          duration: sessionDuration || undefined,
          remarks: sessionRemarks || undefined,
        },
      });
      setSessionTopic('');
      setSessionDuration('');
      setSessionRemarks('');
      setSuccess('Training session added.');
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Failed to add training session.');
    }
  };

  if (!isNew && isLoading) return <CardSkeleton />;

  return (
    <div className="space-y-5">
      <div className="flex items-center justify-between">
        <Button variant="outline" size="sm" icon={<ArrowLeft className="w-4 h-4" />} onClick={() => navigate('/training')}>
          Back to Training Overview
        </Button>
        {!isNew && (
          <div className="flex items-center gap-2">
            <Button variant="outline" size="sm" icon={<CheckCircle2 className="w-3.5 h-3.5" />} onClick={handleComplete} disabled={existing?.training_status === 'COMPLETED'}>
              Mark Completed
            </Button>
            <Button size="sm" icon={<ClipboardCheck className="w-3.5 h-3.5" />} onClick={() => navigate(`/training/assessments/new?recordId=${id}`)}>
              Create Assessment
            </Button>
          </div>
        )}
      </div>

      <PageHeader
        title={isNew ? 'New Shift Training Record' : `Shift Training: ${existing?.engineer_name || ''}`}
        subtitle={isNew ? 'Link training to an existing engineer record (no duplicates).' : `Orbit ID: ${existing?.orbit_id || '—'} • LAM ID: ${existing?.lam_id || 'Pending'}`}
        actions={!isNew && existing ? <TrainingStatusBadge status={existing.training_status} /> : undefined}
      />

      {error && <div className="p-3 rounded-lg bg-red-50 border border-red-200 text-xs text-[#BE1727]">{error}</div>}
      {success && <div className="p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-xs text-emerald-700">{success}</div>}

      <form onSubmit={handleSaveRecord} className="p-5 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-4">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 text-xs">
          <div>
            <label className="block font-medium text-[var(--color-text-secondary)] mb-1">Engineer *</label>
            <select
              value={engineerId}
              onChange={(e) => setEngineerId(e.target.value)}
              disabled={!isNew}
              required
              className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)] bg-white disabled:bg-slate-100"
            >
              <option value="">-- Select Engineer --</option>
              {engineers.map((eng) => (
                <option key={eng.id} value={eng.id}>
                  {eng.name} ({eng.orbitId || 'No Orbit ID'}{eng.customerId ? ` / LAM: ${eng.customerId}` : ''})
                </option>
              ))}
            </select>
          </div>

          <div>
            <label className="block font-medium text-[var(--color-text-secondary)] mb-1">Training Status</label>
            <select value={trainingStatus} onChange={(e) => setTrainingStatus(e.target.value as TrainingStatus)} className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)] bg-white">
              <option value="NOT_STARTED">NOT STARTED</option>
              <option value="SCHEDULED">SCHEDULED</option>
              <option value="IN_PROGRESS">IN PROGRESS</option>
              <option value="COMPLETED">COMPLETED</option>
              <option value="ON_HOLD">ON HOLD</option>
            </select>
          </div>

          <div>
            <label className="block font-medium text-[var(--color-text-secondary)] mb-1">Laptop Issue Date</label>
            <input type="date" value={laptopIssueDate} onChange={(e) => setLaptopIssueDate(e.target.value)} className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)]" />
          </div>

          <div>
            <label className="block font-medium text-[var(--color-text-secondary)] mb-1">Training Start Date</label>
            <input type="date" value={startDate} onChange={(e) => setStartDate(e.target.value)} className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)]" />
          </div>

          <div>
            <label className="block font-medium text-[var(--color-text-secondary)] mb-1">Training Completion Date</label>
            <input type="date" value={completionDate} onChange={(e) => setCompletionDate(e.target.value)} className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)]" />
          </div>
        </div>

        <div className="text-xs">
          <label className="block font-medium text-[var(--color-text-secondary)] mb-1">Remarks</label>
          <textarea rows={3} value={remarks} onChange={(e) => setRemarks(e.target.value)} className="w-full p-3 rounded-lg border border-[var(--color-border)]" placeholder="Optional training notes..." />
        </div>

        <div className="flex justify-end">
          <Button type="submit" size="sm" loading={createRecord.isPending || updateRecord.isPending}>
            {isNew ? 'Create Training Record' : 'Save Changes'}
          </Button>
        </div>
      </form>

      {!isNew && (
        <div className="p-5 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-4">
          <h3 className="text-sm font-semibold text-[var(--color-text-primary)]">Training Sessions (PRE_LAPTOP / POST_LAPTOP)</h3>

          <form onSubmit={handleAddSession} className="grid grid-cols-1 md:grid-cols-5 gap-3 text-xs items-end pb-4 border-b border-[var(--color-border)]">
            <div>
              <label className="block font-medium text-[var(--color-text-secondary)] mb-1">Session Date</label>
              <input type="date" required value={sessionDate} onChange={(e) => setSessionDate(e.target.value)} className="w-full h-9 px-2.5 rounded-lg border border-[var(--color-border)]" />
            </div>
            <div>
              <label className="block font-medium text-[var(--color-text-secondary)] mb-1">Stage</label>
              <select value={sessionStage} onChange={(e) => setSessionStage(e.target.value as TrainingStage)} className="w-full h-9 px-2.5 rounded-lg border border-[var(--color-border)] bg-white">
                <option value="PRE_LAPTOP">PRE_LAPTOP</option>
                <option value="POST_LAPTOP">POST_LAPTOP</option>
              </select>
            </div>
            <div className="md:col-span-2">
              <label className="block font-medium text-[var(--color-text-secondary)] mb-1">Topic *</label>
              <input type="text" required value={sessionTopic} onChange={(e) => setSessionTopic(e.target.value)} placeholder="e.g., Cleanroom safety orientation" className="w-full h-9 px-2.5 rounded-lg border border-[var(--color-border)]" />
            </div>
            <div>
              <label className="block font-medium text-[var(--color-text-secondary)] mb-1">Duration</label>
              <input type="text" value={sessionDuration} onChange={(e) => setSessionDuration(e.target.value)} placeholder="e.g., 2h" className="w-full h-9 px-2.5 rounded-lg border border-[var(--color-border)]" />
            </div>
            <div className="md:col-span-4">
              <input type="text" value={sessionRemarks} onChange={(e) => setSessionRemarks(e.target.value)} placeholder="Session remarks (optional)" className="w-full h-9 px-2.5 rounded-lg border border-[var(--color-border)]" />
            </div>
            <Button type="submit" size="sm" icon={<Plus className="w-3.5 h-3.5" />} loading={addSession.isPending}>
              Add Session
            </Button>
          </form>

          {(existing?.sessions || []).length === 0 ? (
            <p className="text-xs text-[var(--color-text-secondary)] py-4 text-center">No training sessions logged yet.</p>
          ) : (
            <div className="space-y-2.5">
              {existing?.sessions.map((s) => (
                <div key={s.id} className="p-3 rounded-lg border border-[var(--color-border)] bg-[var(--color-surface-subtle,#F8F9FA)] flex flex-col sm:flex-row sm:items-center justify-between gap-2 text-xs">
                  <div>
                    <div className="flex items-center gap-2">
                      <span className="font-semibold text-[var(--color-text-primary)]">{s.topic}</span>
                      <span className={`px-2 py-0.5 rounded text-[10px] font-semibold border ${s.training_stage === 'PRE_LAPTOP' ? 'bg-amber-50 text-amber-800 border-amber-200' : 'bg-sky-50 text-sky-700 border-sky-200'}`}>
                        {s.training_stage}
                      </span>
                    </div>
                    {s.remarks && <p className="text-[var(--color-text-secondary)] mt-0.5">{s.remarks}</p>}
                  </div>
                  <div className="flex items-center gap-3 text-[var(--color-text-secondary)] tabular-nums shrink-0">
                    <span className="inline-flex items-center gap-1"><Calendar className="w-3 h-3" />{s.session_date}</span>
                    {s.duration && <span>{s.duration}</span>}
                    {s.trainer_name && <span>{s.trainer_name}</span>}
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
};

