import React, { useMemo, useState } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import {
  ArrowLeft,
  Building2,
  Calendar,
  CheckCircle2,
  ClipboardCheck,
  Clock,
  Edit3,
  Eye,
  GraduationCap,
  History,
  Info,
  Laptop,
  Layers,
  LayoutDashboard,
  Plus,
  Trash2,
  UserCheck,
} from 'lucide-react';
import {
  useEngineerTrainingSummary,
  useTrainingMutations,
  useTrainingRecord,
  useTrainingRecordActivity,
  useTrainingTrainers,
} from '../hooks/useTraining';
import type { TrainingAssessment, TrainingSession, TrainingStage, TrainingStatus } from '../services/training';
import { PageHeader } from '../components/layout/PageHeader';
import { Button } from '../components/forms/Button';
import { Modal } from '../components/forms/Modal';
import { CardSkeleton } from '../components/common/LoadingSkeleton';
import {
  AssessmentStatusBadge,
  RagBadge,
  TrainingStatusBadge,
} from '../components/training/TrainingBadges';

type DetailTab = 'overview' | 'sessions' | 'assessments' | 'activity';

const TABS: { id: DetailTab; label: string; icon: React.ComponentType<{ className?: string }> }[] = [
  { id: 'overview', label: 'Overview', icon: LayoutDashboard },
  { id: 'sessions', label: 'Training Sessions', icon: Layers },
  { id: 'assessments', label: 'Assessments', icon: ClipboardCheck },
  { id: 'activity', label: 'Activity History', icon: History },
];

export const TrainingRecordDetailPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();

  const [activeTab, setActiveTab] = useState<DetailTab>('overview');
  const [stageFilter, setStageFilter] = useState<'ALL' | TrainingStage>('ALL');
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState<string | null>(null);

  const { data: record, isLoading, isError } = useTrainingRecord(id || '');
  const { data: trainers = [] } = useTrainingTrainers(record?.company_id);
  const { data: engineerSummary, isLoading: loadingAssessments } = useEngineerTrainingSummary(
    record?.engineer_id,
    Boolean(record?.engineer_id),
  );
  const { data: activityItems = [], isLoading: loadingActivity } = useTrainingRecordActivity(
    id || '',
    Boolean(id) && activeTab === 'activity',
  );
  const { updateRecord, completeRecord, addSession, updateSession, deleteAssessment } = useTrainingMutations();
  const [deleteTarget, setDeleteTarget] = useState<TrainingAssessment | null>(null);

  // Add Session form state
  const [sessionDate, setSessionDate] = useState(() => new Date().toISOString().split('T')[0]);
  const [sessionStage, setSessionStage] = useState<TrainingStage>('PRE_LAPTOP');
  const [sessionTopic, setSessionTopic] = useState('');
  const [sessionTrainerId, setSessionTrainerId] = useState('');
  const [sessionDuration, setSessionDuration] = useState('');
  const [sessionRemarks, setSessionRemarks] = useState('');

  // Edit Record Modal state
  const [editOpen, setEditOpen] = useState(false);
  const [editStatus, setEditStatus] = useState<TrainingStatus>('NOT_STARTED');
  const [editTrainerName, setEditTrainerName] = useState('');
  const [editStartDate, setEditStartDate] = useState('');
  const [editCompletionDate, setEditCompletionDate] = useState('');
  const [editRemarks, setEditRemarks] = useState('');

  // Edit Session Modal state
  const [editingSession, setEditingSession] = useState<TrainingSession | null>(null);
  const [esDate, setEsDate] = useState('');
  const [esStage, setEsStage] = useState<TrainingStage>('PRE_LAPTOP');
  const [esTopic, setEsTopic] = useState('');
  const [esTrainerId, setEsTrainerId] = useState('');
  const [esDuration, setEsDuration] = useState('');
  const [esRemarks, setEsRemarks] = useState('');

  const sessions = record?.sessions || [];
  const preCount = useMemo(() => sessions.filter((s) => s.training_stage === 'PRE_LAPTOP').length, [sessions]);
  const postCount = useMemo(() => sessions.filter((s) => s.training_stage === 'POST_LAPTOP').length, [sessions]);
  const filteredSessions = useMemo(
    () => (stageFilter === 'ALL' ? sessions : sessions.filter((s) => s.training_stage === stageFilter)),
    [sessions, stageFilter],
  );

  // All independent assessments for this engineer (newest first)
  const assessments = engineerSummary?.assessments || [];
  const latestApproved = engineerSummary?.latest_approved_assessment || null;

  const openEditRecord = () => {
    if (!record) return;
    setEditStatus(record.training_status);
    setEditTrainerName(record.trainer_name || '');
    setEditStartDate(record.start_date || '');
    setEditCompletionDate(record.completion_date || '');
    setEditRemarks(record.remarks || '');
    setEditOpen(true);
  };

  const handleSaveRecordEdit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!id) return;
    setError(null);
    setSuccess(null);
    try {
      await updateRecord.mutateAsync({
        id,
        data: {
          training_status: editStatus,
          trainer_name: editTrainerName.trim() || null,
          start_date: editStartDate || null,
          completion_date: editCompletionDate || null,
          remarks: editRemarks || null,
        },
      });
      setEditOpen(false);
      setSuccess('Training record updated.');
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Failed to update training record.');
    }
  };

  const handleMarkCompleted = async () => {
    if (!id) return;
    setError(null);
    setSuccess(null);
    try {
      await completeRecord.mutateAsync({
        id,
        data: { completion_date: record?.completion_date || new Date().toISOString().split('T')[0] },
      });
      setSuccess('Training marked as COMPLETED. Assessments remain independent.');
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Failed to mark training completed.');
    }
  };

  const handleAddSession = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!id || !sessionTopic.trim()) return;
    setError(null);
    setSuccess(null);
    try {
      await addSession.mutateAsync({
        recordId: id,
        data: {
          session_date: sessionDate,
          training_stage: sessionStage,
          topic: sessionTopic.trim(),
          trainer_user_id: sessionTrainerId || record?.trainer_user_id || undefined,
          duration: sessionDuration.trim() || undefined,
          remarks: sessionRemarks.trim() || undefined,
        },
      });
      setSessionTopic('');
      setSessionDuration('');
      setSessionRemarks('');
      setSuccess(`${sessionStage} training session added.`);
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Failed to add training session.');
    }
  };

  const openEditSession = (s: TrainingSession) => {
    setEditingSession(s);
    setEsDate(s.session_date);
    setEsStage(s.training_stage);
    setEsTopic(s.topic);
    setEsTrainerId(s.trainer_user_id || '');
    setEsDuration(s.duration || '');
    setEsRemarks(s.remarks || '');
  };

  const handleSaveSessionEdit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!editingSession || !esTopic.trim()) return;
    setError(null);
    setSuccess(null);
    try {
      await updateSession.mutateAsync({
        sessionId: editingSession.id,
        data: {
          session_date: esDate,
          training_stage: esStage,
          topic: esTopic.trim(),
          trainer_user_id: esTrainerId || undefined,
          duration: esDuration.trim() || undefined,
          remarks: esRemarks.trim() || undefined,
        },
      });
      setEditingSession(null);
      setSuccess('Training session updated.');
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Failed to update training session.');
    }
  };

  if (isLoading) return <CardSkeleton />;

  if (isError || !record) {
    return (
      <div className="space-y-4">
        <Button variant="outline" size="sm" icon={<ArrowLeft className="w-4 h-4" />} onClick={() => navigate('/training')}>
          Back to Training Overview
        </Button>
        <div className="p-6 bg-white border border-red-200 rounded-xl text-sm text-[#BE1727]">
          Training record could not be loaded or you do not have permission to view it.
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-5 pb-10">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <Button variant="outline" size="sm" icon={<ArrowLeft className="w-4 h-4" />} onClick={() => navigate('/training')}>
          Back to Training Overview
        </Button>
        <div className="flex flex-wrap items-center gap-2">
          <Button variant="outline" size="sm" icon={<Edit3 className="w-3.5 h-3.5" />} onClick={openEditRecord}>
            Edit Record
          </Button>
          {record.training_status !== 'COMPLETED' && (
            <Button
              variant="outline"
              size="sm"
              icon={<CheckCircle2 className="w-3.5 h-3.5" />}
              loading={completeRecord.isPending}
              onClick={handleMarkCompleted}
            >
              Mark Completed
            </Button>
          )}
          <Button
            size="sm"
            icon={<Plus className="w-3.5 h-3.5" />}
            onClick={() => navigate(`/training/assessments/new?recordId=${record.id}`)}
          >
            New Assessment
          </Button>
        </div>
      </div>

      <PageHeader
        title={`${record.engineer_name || 'Engineer'} — ${record.program_name || 'Shift Training'}`}
        subtitle={`Company: ${record.company_name || '—'} • Orbit ID: ${record.orbit_id || '—'} • LAM ID: ${record.lam_id || 'Pending'}`}
        actions={<TrainingStatusBadge status={record.training_status} />}
      />

      {error && (
        <div className="p-3 rounded-lg bg-red-50 border border-red-200 text-xs text-[#BE1727] flex items-center gap-2">
          <Info className="w-4 h-4 shrink-0" />
          <span>{error}</span>
        </div>
      )}
      {success && (
        <div className="p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-xs text-emerald-700 flex items-center gap-2">
          <CheckCircle2 className="w-4 h-4 shrink-0" />
          <span>{success}</span>
        </div>
      )}

      {/* 4-Tab Navigation */}
      <div className="border-b border-[var(--color-border)] flex items-center gap-1 overflow-x-auto">
        {TABS.map((t) => {
          const Icon = t.icon;
          const isActive = activeTab === t.id;
          const badge =
            t.id === 'sessions'
              ? sessions.length
              : t.id === 'assessments'
                ? assessments.length
                : null;
          return (
            <button
              key={t.id}
              type="button"
              onClick={() => setActiveTab(t.id)}
              className={`inline-flex items-center gap-2 px-4 py-2.5 text-xs font-semibold border-b-2 transition-colors whitespace-nowrap ${
                isActive
                  ? 'border-[#BE1727] text-[#BE1727] bg-[#F9EDEE]/40'
                  : 'border-transparent text-[#737D83] hover:text-[#27343A] hover:bg-slate-50'
              }`}
            >
              <Icon className="w-3.5 h-3.5" />
              <span>{t.label}</span>
              {badge !== null && (
                <span
                  className={`px-1.5 py-0.5 rounded-full text-[10px] tabular-nums ${
                    isActive ? 'bg-[#BE1727]/15 text-[#BE1727]' : 'bg-slate-100 text-[#737D83]'
                  }`}
                >
                  {badge}
                </span>
              )}
            </button>
          );
        })}
      </div>

      {/* TAB 1: OVERVIEW */}
      {activeTab === 'overview' && (
        <div className="space-y-4">
          {/* Summary KPI Row */}
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-3">
            <div className="p-4 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)]">
              <p className="text-[11px] font-medium text-[#737D83]">Total Sessions</p>
              <p className="text-2xl font-semibold text-[#27343A] mt-1 tabular-nums">{sessions.length}</p>
              <p className="text-[11px] text-[#737D83] mt-1">
                {preCount} Pre-Laptop • {postCount} Post-Laptop
              </p>
            </div>
            <div className="p-4 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)]">
              <p className="text-[11px] font-medium text-[#737D83]">Assessments</p>
              <p className="text-2xl font-semibold text-[#27343A] mt-1 tabular-nums">{assessments.length}</p>
              <p className="text-[11px] text-[#737D83] mt-1">Independent evaluations</p>
            </div>
            <div className="p-4 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)]">
              <p className="text-[11px] font-medium text-[#737D83]">Latest Approved Score</p>
              <p className="text-2xl font-semibold text-[#27343A] mt-1 tabular-nums">
                {latestApproved?.total_score != null ? `${latestApproved.total_score}/70` : '—'}
              </p>
              <div className="mt-1">
                {latestApproved?.rag_classification ? (
                  <RagBadge rag={latestApproved.rag_classification} />
                ) : (
                  <span className="text-[11px] text-[#737D83]">No approved assessment</span>
                )}
              </div>
            </div>
            <div className="p-4 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)]">
              <p className="text-[11px] font-medium text-[#737D83]">Laptop Issue Date</p>
              <p className="text-sm font-semibold text-[#27343A] mt-2 tabular-nums flex items-center gap-1.5">
                <Laptop className="w-4 h-4 text-[#8FAABD]" />
                {record.laptop_issue_date || <span className="text-[#737D83] font-medium">Not issued</span>}
              </p>
              <p className="text-[11px] text-[#737D83] mt-1">Read-only profile field</p>
            </div>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
            {/* Engineer & Program Metadata */}
            <div className="lg:col-span-2 p-5 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-4">
              <h3 className="text-sm font-semibold text-[#27343A]">Training Record Summary</h3>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 text-xs">
                <div className="flex items-start gap-2.5">
                  <Building2 className="w-4 h-4 text-[#8FAABD] mt-0.5 shrink-0" />
                  <div>
                    <p className="text-[#737D83]">Company</p>
                    <p className="font-semibold text-[#27343A]">{record.company_name || '—'}</p>
                  </div>
                </div>
                <div className="flex items-start gap-2.5">
                  <GraduationCap className="w-4 h-4 text-[#293E40] mt-0.5 shrink-0" />
                  <div>
                    <p className="text-[#737D83]">Training Program</p>
                    <p className="font-semibold text-[#27343A]">{record.program_name || 'Shift Training'}</p>
                  </div>
                </div>
                <div className="flex items-start gap-2.5">
                  <UserCheck className="w-4 h-4 text-[#8FAABD] mt-0.5 shrink-0" />
                  <div>
                    <p className="text-[#737D83]">Assigned Trainer</p>
                    <p className="font-semibold text-[#27343A]">{record.trainer_name || 'Unassigned'}</p>
                  </div>
                </div>
                <div className="flex items-start gap-2.5">
                  <Calendar className="w-4 h-4 text-[#8FAABD] mt-0.5 shrink-0" />
                  <div>
                    <p className="text-[#737D83]">Training Dates</p>
                    <p className="font-semibold text-[#27343A] tabular-nums">
                      Start: {record.start_date || '—'} • Completed: {record.completion_date || '—'}
                    </p>
                  </div>
                </div>
              </div>

              <div className="pt-3 border-t border-[var(--color-border)] text-xs">
                <p className="text-[#737D83] font-medium mb-1">Remarks</p>
                <p className="text-[#27343A] whitespace-pre-wrap">
                  {record.remarks || 'No kickoff remarks recorded.'}
                </p>
              </div>
            </div>

            {/* Stage Progress & Quick Actions */}
            <div className="p-5 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-4">
              <h3 className="text-sm font-semibold text-[#27343A]">Training Progress</h3>
              <div className="space-y-3 text-xs">
                <div>
                  <div className="flex justify-between mb-1">
                    <span className="text-[#737D83]">PRE_LAPTOP Sessions</span>
                    <span className="font-semibold text-[#27343A] tabular-nums">{preCount}</span>
                  </div>
                  <div className="h-2 rounded-full bg-slate-100 overflow-hidden">
                    <div
                      className="h-full bg-amber-500 rounded-full transition-all"
                      style={{ width: sessions.length ? `${(preCount / sessions.length) * 100}%` : '0%' }}
                    />
                  </div>
                </div>
                <div>
                  <div className="flex justify-between mb-1">
                    <span className="text-[#737D83]">POST_LAPTOP Sessions</span>
                    <span className="font-semibold text-[#27343A] tabular-nums">{postCount}</span>
                  </div>
                  <div className="h-2 rounded-full bg-slate-100 overflow-hidden">
                    <div
                      className="h-full bg-[#293E40] rounded-full transition-all"
                      style={{ width: sessions.length ? `${(postCount / sessions.length) * 100}%` : '0%' }}
                    />
                  </div>
                </div>
              </div>
              <div className="pt-3 border-t border-[var(--color-border)] space-y-2">
                <Button variant="outline" size="sm" className="w-full" onClick={() => setActiveTab('sessions')}>
                  Manage Training Sessions
                </Button>
                <Button
                  size="sm"
                  className="w-full"
                  onClick={() => navigate(`/training/assessments/new?recordId=${record.id}`)}
                >
                  Create Independent Assessment
                </Button>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* TAB 2: TRAINING SESSIONS */}
      {activeTab === 'sessions' && (
        <div className="space-y-4">
          {/* Add Session Card */}
          <form
            onSubmit={handleAddSession}
            className="p-5 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-4"
          >
            <div className="flex flex-wrap items-center justify-between gap-2 pb-3 border-b border-[var(--color-border)]">
              <div>
                <h3 className="text-sm font-semibold text-[#27343A]">Add Training Session</h3>
                <p className="text-[11px] text-[#737D83]">
                  Log unlimited PRE_LAPTOP and POST_LAPTOP sessions for this engineer.
                </p>
              </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-3 text-xs">
              <div>
                <label className="block font-medium text-[#27343A] mb-1">Session Date *</label>
                <input
                  type="date"
                  required
                  value={sessionDate}
                  onChange={(e) => setSessionDate(e.target.value)}
                  className="w-full h-9 px-2.5 rounded-lg border border-[var(--color-border)] bg-white"
                />
              </div>
              <div>
                <label className="block font-medium text-[#27343A] mb-1">Training Stage *</label>
                <select
                  value={sessionStage}
                  onChange={(e) => setSessionStage(e.target.value as TrainingStage)}
                  className="w-full h-9 px-2.5 rounded-lg border border-[var(--color-border)] bg-white"
                >
                  <option value="PRE_LAPTOP">PRE_LAPTOP</option>
                  <option value="POST_LAPTOP">POST_LAPTOP</option>
                </select>
              </div>
              <div className="lg:col-span-2">
                <label className="block font-medium text-[#27343A] mb-1">Training Topic *</label>
                <input
                  type="text"
                  required
                  value={sessionTopic}
                  onChange={(e) => setSessionTopic(e.target.value)}
                  placeholder="e.g., Cleanroom safety orientation & fab SOP"
                  className="w-full h-9 px-2.5 rounded-lg border border-[var(--color-border)] bg-white"
                />
              </div>
              <div>
                <label className="block font-medium text-[#27343A] mb-1">Duration</label>
                <input
                  type="text"
                  value={sessionDuration}
                  onChange={(e) => setSessionDuration(e.target.value)}
                  placeholder="e.g., 2h 30m"
                  className="w-full h-9 px-2.5 rounded-lg border border-[var(--color-border)] bg-white"
                />
              </div>
              <div className="md:col-span-1 lg:col-span-2">
                <label className="block font-medium text-[#27343A] mb-1">Trainer</label>
                <select
                  value={sessionTrainerId}
                  onChange={(e) => setSessionTrainerId(e.target.value)}
                  className="w-full h-9 px-2.5 rounded-lg border border-[var(--color-border)] bg-white"
                >
                  <option value="">Default ({record.trainer_name || 'Current user'})</option>
                  {trainers.map((t) => (
                    <option key={t.user_id} value={t.user_id}>
                      {t.full_name} ({t.role})
                    </option>
                  ))}
                </select>
              </div>
              <div className="md:col-span-1 lg:col-span-2">
                <label className="block font-medium text-[#27343A] mb-1">Remarks</label>
                <input
                  type="text"
                  value={sessionRemarks}
                  onChange={(e) => setSessionRemarks(e.target.value)}
                  placeholder="Optional observations or follow-ups"
                  className="w-full h-9 px-2.5 rounded-lg border border-[var(--color-border)] bg-white"
                />
              </div>
              <div className="flex items-end">
                <Button type="submit" size="sm" className="w-full h-9" icon={<Plus className="w-3.5 h-3.5" />} loading={addSession.isPending}>
                  Add Session
                </Button>
              </div>
            </div>
          </form>

          {/* Session List */}
          <div className="p-5 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-4">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h3 className="text-sm font-semibold text-[#27343A]">
                Logged Sessions ({filteredSessions.length})
              </h3>
              <div className="inline-flex rounded-lg border border-[var(--color-border)] p-0.5 bg-[#F8F9FA] text-[11px]">
                {(['ALL', 'PRE_LAPTOP', 'POST_LAPTOP'] as const).map((st) => (
                  <button
                    key={st}
                    type="button"
                    onClick={() => setStageFilter(st)}
                    className={`px-2.5 py-1 rounded-md font-medium transition-colors ${
                      stageFilter === st
                        ? 'bg-white text-[#27343A] shadow-sm'
                        : 'text-[#737D83] hover:text-[#27343A]'
                    }`}
                  >
                    {st === 'ALL' ? `All (${sessions.length})` : st === 'PRE_LAPTOP' ? `PRE_LAPTOP (${preCount})` : `POST_LAPTOP (${postCount})`}
                  </button>
                ))}
              </div>
            </div>

            {filteredSessions.length === 0 ? (
              <div className="py-8 text-center rounded-lg border border-dashed border-[var(--color-border)] bg-[#F8F9FA]">
                <Layers className="w-6 h-6 text-[#8FAABD] mx-auto mb-2" />
                <p className="text-xs font-medium text-[#27343A]">No training sessions logged yet</p>
                <p className="text-[11px] text-[#737D83] mt-0.5">
                  Use the form above to record PRE_LAPTOP or POST_LAPTOP sessions.
                </p>
              </div>
            ) : (
              <div className="space-y-2.5">
                {filteredSessions.map((s) => (
                  <div
                    key={s.id}
                    className="p-3.5 rounded-lg border border-[var(--color-border)] bg-[#F8F9FA] flex flex-col sm:flex-row sm:items-center justify-between gap-3 text-xs"
                  >
                    <div className="space-y-1">
                      <div className="flex flex-wrap items-center gap-2">
                        <span className="font-semibold text-[#27343A]">{s.topic}</span>
                        <span
                          className={`px-2 py-0.5 rounded text-[10px] font-semibold border ${
                            s.training_stage === 'PRE_LAPTOP'
                              ? 'bg-amber-50 text-amber-800 border-amber-200'
                              : 'bg-sky-50 text-sky-700 border-sky-200'
                          }`}
                        >
                          {s.training_stage}
                        </span>
                      </div>
                      {s.remarks && <p className="text-[#737D83]">{s.remarks}</p>}
                    </div>
                    <div className="flex flex-wrap items-center gap-3 text-[#737D83] shrink-0">
                      <span className="inline-flex items-center gap-1 tabular-nums">
                        <Calendar className="w-3 h-3" /> {s.session_date}
                      </span>
                      {s.duration && (
                        <span className="inline-flex items-center gap-1">
                          <Clock className="w-3 h-3" /> {s.duration}
                        </span>
                      )}
                      {s.trainer_name && (
                        <span className="inline-flex items-center gap-1">
                          <UserCheck className="w-3 h-3" /> {s.trainer_name}
                        </span>
                      )}
                      <Button variant="outline" size="sm" onClick={() => openEditSession(s)}>
                        Edit
                      </Button>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      )}

      {/* TAB 3: ASSESSMENTS */}
      {activeTab === 'assessments' && (
        <div className="p-5 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div>
              <h3 className="text-sm font-semibold text-[#27343A]">
                Engineer Assessments ({assessments.length})
              </h3>
              <p className="text-[11px] text-[#737D83]">
                Independent 7-criterion evaluations for {record.engineer_name}. Creating a new assessment never overwrites previous records.
              </p>
            </div>
            <Button
              size="sm"
              icon={<Plus className="w-3.5 h-3.5" />}
              onClick={() => navigate(`/training/assessments/new?recordId=${record.id}`)}
            >
              Create New Assessment
            </Button>
          </div>

          {loadingAssessments ? (
            <CardSkeleton />
          ) : assessments.length === 0 ? (
            <div className="py-10 text-center rounded-lg border border-dashed border-[var(--color-border)] bg-[#F8F9FA]">
              <ClipboardCheck className="w-6 h-6 text-[#8FAABD] mx-auto mb-2" />
              <p className="text-xs font-medium text-[#27343A]">No assessments recorded for this engineer yet</p>
              <p className="text-[11px] text-[#737D83] mt-0.5 mb-3">
                Assessments are scored independently across 7 criteria (total / 70 with automatic RAG).
              </p>
              <Button
                size="sm"
                icon={<Plus className="w-3.5 h-3.5" />}
                onClick={() => navigate(`/training/assessments/new?recordId=${record.id}`)}
              >
                Create First Assessment
              </Button>
            </div>
          ) : (
            <div className="overflow-x-auto border border-[var(--color-border)] rounded-lg">
              <table className="w-full text-left text-xs">
                <thead className="bg-[#F8F9FA] text-[#737D83] border-b border-[var(--color-border)]">
                  <tr>
                    <th className="py-2.5 px-3 font-semibold">Assessment Date</th>
                    <th className="py-2.5 px-3 font-semibold">Rev</th>
                    <th className="py-2.5 px-3 font-semibold">Assessor</th>
                    <th className="py-2.5 px-3 font-semibold text-right">Total Score</th>
                    <th className="py-2.5 px-3 font-semibold">RAG</th>
                    <th className="py-2.5 px-3 font-semibold">Status</th>
                    <th className="py-2.5 px-3 font-semibold text-right">Actions</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[var(--color-border)]">
                  {assessments.map((a) => (
                    <tr key={a.id} className="hover:bg-slate-50/70">
                      <td className="py-2.5 px-3 tabular-nums font-medium text-[#27343A]">
                        {a.assessment_date}
                      </td>
                      <td className="py-2.5 px-3 tabular-nums text-[#737D83]">#{a.revision_number}</td>
                      <td className="py-2.5 px-3 text-[#27343A]">{a.assessor_name || '—'}</td>
                      <td className="py-2.5 px-3 text-right font-semibold tabular-nums text-[#27343A]">
                        {a.total_score != null ? `${a.total_score} / 70` : '—'}
                      </td>
                      <td className="py-2.5 px-3">
                        <RagBadge rag={a.rag_classification} />
                      </td>
                      <td className="py-2.5 px-3">
                        <AssessmentStatusBadge status={a.assessment_status} />
                      </td>
                      <td className="py-2.5 px-3 text-right">
                        <div className="inline-flex items-center gap-1.5">
                          <Button
                            variant="outline"
                            size="sm"
                            icon={<Eye className="w-3.5 h-3.5" />}
                            onClick={() => navigate(`/training/assessments/${a.id}`)}
                          >
                            View Details
                          </Button>
                          <Button
                            variant="outline"
                            size="sm"
                            className="text-[#BE1727] border-red-200 hover:bg-red-50"
                            icon={<Trash2 className="w-3.5 h-3.5" />}
                            onClick={() => setDeleteTarget(a)}
                          >
                            Delete
                          </Button>
                        </div>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      )}

      {/* TAB 4: ACTIVITY HISTORY */}
      {activeTab === 'activity' && (
        <div className="p-5 bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] space-y-4">
          <div>
            <h3 className="text-sm font-semibold text-[#27343A]">Activity History</h3>
            <p className="text-[11px] text-[#737D83]">
              Audit trail of record updates, sessions added, and assessment workflow events.
            </p>
          </div>

          {loadingActivity ? (
            <CardSkeleton />
          ) : activityItems.length === 0 ? (
            <div className="py-8 text-center rounded-lg border border-dashed border-[var(--color-border)] bg-[#F8F9FA] text-xs text-[#737D83]">
              No activity history logged yet.
            </div>
          ) : (
            <div className="space-y-2.5">
              {activityItems.map((ev) => (
                <div
                  key={ev.id}
                  className="p-3.5 rounded-lg border border-[var(--color-border)] bg-[#F8F9FA] flex flex-col sm:flex-row sm:items-start justify-between gap-2 text-xs"
                >
                  <div className="space-y-1">
                    <div className="flex flex-wrap items-center gap-2">
                      <span
                        className={`px-2 py-0.5 rounded text-[10px] font-semibold border ${
                          ev.source === 'ASSESSMENT'
                            ? 'bg-emerald-50 text-emerald-700 border-emerald-200'
                            : ev.source === 'SESSION'
                              ? 'bg-sky-50 text-sky-700 border-sky-200'
                              : 'bg-slate-100 text-slate-700 border-slate-200'
                        }`}
                      >
                        {ev.source}
                      </span>
                      <span className="font-semibold text-[#27343A]">{ev.description}</span>
                    </div>
                    {ev.reason && (
                      <p className="text-[#737D83]">
                        Reason: <span className="text-[#27343A]">{ev.reason}</span>
                      </p>
                    )}
                    {ev.performed_by_name && (
                      <p className="text-[11px] text-[#737D83]">By {ev.performed_by_name}</p>
                    )}
                  </div>
                  <span className="text-[11px] text-[#737D83] tabular-nums shrink-0">
                    {new Date(ev.created_at).toLocaleString()}
                  </span>
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      {/* Edit Training Record Modal */}
      <Modal isOpen={editOpen} onClose={() => setEditOpen(false)} title="Edit Training Record">
        <form onSubmit={handleSaveRecordEdit} className="space-y-3 text-xs">
          <div>
            <label className="block font-medium text-[#27343A] mb-1">Training Status</label>
            <select
              value={editStatus}
              onChange={(e) => setEditStatus(e.target.value as TrainingStatus)}
              className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)] bg-white"
            >
              <option value="NOT_STARTED">Not Started</option>
              <option value="SCHEDULED">Scheduled</option>
              <option value="IN_PROGRESS">In Progress</option>
              <option value="ON_HOLD">On Hold</option>
              <option value="COMPLETED">Completed</option>
            </select>
          </div>
          <div>
            <label className="block font-medium text-[#27343A] mb-1">Assigned Trainer</label>
            <input
              type="text"
              value={editTrainerName}
              onChange={(e) => setEditTrainerName(e.target.value)}
              placeholder="e.g., Rahul Sharma"
              maxLength={150}
              className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)] bg-white"
            />
          </div>
          <div className="grid grid-cols-2 gap-3">
            <div>
              <label className="block font-medium text-[#27343A] mb-1">Start Date</label>
              <input
                type="date"
                value={editStartDate}
                onChange={(e) => setEditStartDate(e.target.value)}
                className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)]"
              />
            </div>
            <div>
              <label className="block font-medium text-[#27343A] mb-1">Completion Date</label>
              <input
                type="date"
                value={editCompletionDate}
                onChange={(e) => setEditCompletionDate(e.target.value)}
                className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)]"
              />
            </div>
          </div>
          <div>
            <label className="block font-medium text-[#27343A] mb-1">Remarks</label>
            <textarea
              rows={3}
              value={editRemarks}
              onChange={(e) => setEditRemarks(e.target.value)}
              className="w-full p-2.5 rounded-lg border border-[var(--color-border)]"
            />
          </div>
          <div className="flex justify-end gap-2 pt-2">
            <Button variant="outline" size="sm" type="button" onClick={() => setEditOpen(false)}>
              Cancel
            </Button>
            <Button type="submit" size="sm" loading={updateRecord.isPending}>
              Save Changes
            </Button>
          </div>
        </form>
      </Modal>

      {/* Edit Training Session Modal */}
      <Modal
        isOpen={Boolean(editingSession)}
        onClose={() => setEditingSession(null)}
        title="Edit Training Session"
      >
        <form onSubmit={handleSaveSessionEdit} className="space-y-3 text-xs">
          <div className="grid grid-cols-2 gap-3">
            <div>
              <label className="block font-medium text-[#27343A] mb-1">Session Date *</label>
              <input
                type="date"
                required
                value={esDate}
                onChange={(e) => setEsDate(e.target.value)}
                className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)]"
              />
            </div>
            <div>
              <label className="block font-medium text-[#27343A] mb-1">Training Stage *</label>
              <select
                value={esStage}
                onChange={(e) => setEsStage(e.target.value as TrainingStage)}
                className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)] bg-white"
              >
                <option value="PRE_LAPTOP">PRE_LAPTOP</option>
                <option value="POST_LAPTOP">POST_LAPTOP</option>
              </select>
            </div>
          </div>
          <div>
            <label className="block font-medium text-[#27343A] mb-1">Topic *</label>
            <input
              type="text"
              required
              value={esTopic}
              onChange={(e) => setEsTopic(e.target.value)}
              className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)]"
            />
          </div>
          <div className="grid grid-cols-2 gap-3">
            <div>
              <label className="block font-medium text-[#27343A] mb-1">Trainer</label>
              <select
                value={esTrainerId}
                onChange={(e) => setEsTrainerId(e.target.value)}
                className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)] bg-white"
              >
                <option value="">Keep current</option>
                {trainers.map((t) => (
                  <option key={t.user_id} value={t.user_id}>
                    {t.full_name}
                  </option>
                ))}
              </select>
            </div>
            <div>
              <label className="block font-medium text-[#27343A] mb-1">Duration</label>
              <input
                type="text"
                value={esDuration}
                onChange={(e) => setEsDuration(e.target.value)}
                className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)]"
              />
            </div>
          </div>
          <div>
            <label className="block font-medium text-[#27343A] mb-1">Remarks</label>
            <textarea
              rows={2}
              value={esRemarks}
              onChange={(e) => setEsRemarks(e.target.value)}
              className="w-full p-2.5 rounded-lg border border-[var(--color-border)]"
            />
          </div>
          <div className="flex justify-end gap-2 pt-2">
            <Button variant="outline" size="sm" type="button" onClick={() => setEditingSession(null)}>
              Cancel
            </Button>
            <Button type="submit" size="sm" loading={updateSession.isPending}>
              Update Session
            </Button>
          </div>
        </form>
      </Modal>

      {/* Delete Assessment Confirmation Modal */}
      <Modal
        isOpen={Boolean(deleteTarget)}
        onClose={() => setDeleteTarget(null)}
        title="Delete Assessment"
      >
        <div className="space-y-4 text-xs">
          <p className="text-[#27343A]">
            Permanently delete assessment Rev <strong>{deleteTarget?.revision_number}</strong> ({deleteTarget?.assessment_date})? This action cannot be undone.
          </p>
          <div className="flex justify-end gap-2">
            <Button variant="outline" size="sm" onClick={() => setDeleteTarget(null)}>
              Cancel
            </Button>
            <Button
              size="sm"
              loading={deleteAssessment.isPending}
              onClick={async () => {
                if (!deleteTarget) return;
                try {
                  await deleteAssessment.mutateAsync(deleteTarget.id);
                  setDeleteTarget(null);
                  setSuccess('Assessment deleted.');
                } catch (err: any) {
                  setError(err?.response?.data?.detail || 'Failed to delete assessment.');
                  setDeleteTarget(null);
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

