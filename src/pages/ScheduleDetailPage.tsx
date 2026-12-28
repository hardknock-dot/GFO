import React, { useState, useMemo } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import {
  ArrowLeft,
  Calendar,
  MapPin,
  Building2,
  User,
  Briefcase,
  MessageSquare,
  BookOpen,
  Plus,
  Clock,
  CheckCircle2,
  AlertCircle,
} from 'lucide-react';
import { useScheduleDetail } from '../hooks/useSchedule';
import { useDeploymentDiaries, useCreateDeploymentDiary } from '../hooks/useDeploymentDiary';
import { useAuth } from '../context/AuthContext';
import { useCompany } from '../context/CompanyContext';
import { getShiftTypeLabel } from '../services/schedule';
import { PageHeader } from '../components/layout/PageHeader';
import { Button } from '../components/forms/Button';
import { Modal } from '../components/forms/Modal';
import { CardSkeleton } from '../components/common/LoadingSkeleton';
import { ErrorState } from '../components/common/ErrorState';

export const ScheduleDetailPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const { canEdit } = useAuth();
  const { currentCompany } = useCompany();
  const isLam =
    (currentCompany.company_id || currentCompany.id) === '11b9d863-b83c-4af3-8db5-b6e773f78235' ||
    (currentCompany.code || '').trim().toLowerCase() === 'lam' ||
    (currentCompany.short_name || '').trim().toLowerCase() === 'lam';

  const { data: schedule, isLoading, isError, refetch } = useScheduleDetail(id || '');
  const {
    data: diaryRes,
    isLoading: diaryLoading,
    isError: diaryError,
    refetch: refetchDiary,
  } = useDeploymentDiaries({
    schedule_id: id,
    page: 1,
    page_size: 100,
  });

  const createDiaryMutation = useCreateDeploymentDiary();
  const [modalOpen, setModalOpen] = useState(false);
  const [entryDate, setEntryDate] = useState(() => new Date().toISOString().split('T')[0]);
  const [entryText, setEntryText] = useState('');
  const [formError, setFormError] = useState<string | null>(null);

  const diaryEntries = useMemo(() => {
    const items = diaryRes?.items || [];
    return [...items].sort((a, b) => (b.entry_date || '').localeCompare(a.entry_date || ''));
  }, [diaryRes]);

  const handleAddDiary = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!schedule || !id) return;
    if (!entryText.trim()) {
      setFormError('Please enter deployment diary notes.');
      return;
    }
    setFormError(null);
    try {
      await createDiaryMutation.mutateAsync({
        engineer_id: schedule.engineerId,
        schedule_id: id,
        entry_date: entryDate,
        entry: entryText.trim(),
      });
      setEntryText('');
      setModalOpen(false);
      refetchDiary();
    } catch (err: any) {
      setFormError(err?.response?.data?.detail || 'Failed to save diary entry.');
    }
  };

  if (isLoading) {
    return (
      <div className="space-y-6">
        <CardSkeleton />
        <CardSkeleton />
      </div>
    );
  }

  if (isError || !schedule) {
    return (
      <ErrorState
        title="Schedule Not Found"
        message="Unable to load deployment details for this schedule."
        onRetry={() => refetch()}
      />
    );
  }

  const statusLabel = schedule.scheduleStatus || schedule.status || 'Scheduled';
  const isAddressed = schedule.commentStatus === 'ADDRESSED' || schedule.commentAdressal;

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <Button
          variant="outline"
          size="sm"
          icon={<ArrowLeft className="w-4 h-4" />}
          onClick={() => navigate(-1)}
        >
          Back
        </Button>
      </div>

      <PageHeader
        title={`Deployment: ${schedule.engineerName || 'Field Engineer'}`}
        subtitle={`${schedule.supportType || 'Deployment'} • ${schedule.country || 'Location N/A'}`}
        actions={
          schedule.engineerId ? (
            <Button
              variant="outline"
              size="sm"
              icon={<User className="w-4 h-4" />}
              onClick={() => navigate(`/engineers/${schedule.engineerId}`)}
            >
              View Engineer Profile
            </Button>
          ) : undefined
        }
      />

      {/* Deployment Details Card */}
      <div className="p-6 bg-[var(--color-card)] border border-[var(--color-border)] rounded-2xl shadow-sm space-y-5">
        <div className="flex flex-wrap items-center justify-between gap-3 pb-4 border-b border-[var(--color-border)]">
          <div className="flex items-center space-x-2.5">
            <div className="p-2 rounded-xl bg-[var(--color-accent-soft)] text-[var(--color-primary)]">
              <Briefcase className="w-5 h-5" />
            </div>
            <div>
              <h2 className="text-base font-bold text-[var(--color-text-primary)]">
                Deployment Details
              </h2>
              <p className="text-xs text-[var(--color-text-secondary)]">
                Schedule ID: <span className="font-mono">{schedule.id}</span>
              </p>
            </div>
          </div>

          <span className="px-3 py-1 rounded-full text-xs font-semibold bg-[var(--color-accent-soft)] text-[var(--color-primary)] border border-[var(--color-border)]">
            {statusLabel}
          </span>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
          <div className="p-3.5 rounded-xl border border-[var(--color-border)] bg-[var(--color-bg)]/50">
            <div className="flex items-center space-x-2 text-xs text-[var(--color-text-secondary)] mb-1">
              <User className="w-3.5 h-3.5" />
              <span>Engineer</span>
            </div>
            <p className="text-sm font-semibold text-[var(--color-text-primary)]">
              {schedule.engineerName || '—'}
            </p>
          </div>

          <div className="p-3.5 rounded-xl border border-[var(--color-border)] bg-[var(--color-bg)]/50">
            <div className="flex items-center space-x-2 text-xs text-[var(--color-text-secondary)] mb-1">
              <Briefcase className="w-3.5 h-3.5" />
              <span>Support Type</span>
            </div>
            <p className="text-sm font-semibold text-[var(--color-text-primary)]">
              {schedule.supportType || '—'}
            </p>
          </div>

          {isLam && (
            <div className="p-3.5 rounded-xl border border-[var(--color-border)] bg-[var(--color-bg)]/50">
              <div className="flex items-center space-x-2 text-xs text-[var(--color-text-secondary)] mb-1">
                <Clock className="w-3.5 h-3.5" />
                <span>Shift Type</span>
              </div>
              <p className="text-sm font-semibold text-[var(--color-text-primary)]">
                {getShiftTypeLabel(schedule.shiftType)}
              </p>
            </div>
          )}

          <div className="p-3.5 rounded-xl border border-[var(--color-border)] bg-[var(--color-bg)]/50">
            <div className="flex items-center space-x-2 text-xs text-[var(--color-text-secondary)] mb-1">
              <MapPin className="w-3.5 h-3.5" />
              <span>Country & City</span>
            </div>
            <p className="text-sm font-semibold text-[var(--color-text-primary)]">
              {[schedule.country, schedule.fabCity].filter(Boolean).join(' — ') || '—'}
            </p>
          </div>

          <div className="p-3.5 rounded-xl border border-[var(--color-border)] bg-[var(--color-bg)]/50">
            <div className="flex items-center space-x-2 text-xs text-[var(--color-text-secondary)] mb-1">
              <Building2 className="w-3.5 h-3.5" />
              <span>Fab / Site Location</span>
            </div>
            <p className="text-sm font-semibold text-[var(--color-text-primary)]">
              {schedule.fabSite || schedule.siteLocation || '—'}
            </p>
          </div>

          <div className="p-3.5 rounded-xl border border-[var(--color-border)] bg-[var(--color-bg)]/50">
            <div className="flex items-center space-x-2 text-xs text-[var(--color-text-secondary)] mb-1">
              <Calendar className="w-3.5 h-3.5" />
              <span>Start Date</span>
            </div>
            <p className="text-sm font-semibold text-[var(--color-text-primary)]">
              {schedule.startDate || '—'}
            </p>
          </div>

          <div className="p-3.5 rounded-xl border border-[var(--color-border)] bg-[var(--color-bg)]/50">
            <div className="flex items-center space-x-2 text-xs text-[var(--color-text-secondary)] mb-1">
              <Calendar className="w-3.5 h-3.5" />
              <span>End Date</span>
            </div>
            <p className="text-sm font-semibold text-[var(--color-text-primary)]">
              {schedule.endDate || 'Ongoing / Open'}
            </p>
          </div>

          {schedule.seniorEngineerName && (
            <div className="p-3.5 rounded-xl border border-[var(--color-border)] bg-[var(--color-bg)]/50">
              <div className="flex items-center space-x-2 text-xs text-[var(--color-text-secondary)] mb-1">
                <User className="w-3.5 h-3.5" />
                <span>Senior Engineer</span>
              </div>
              <p className="text-sm font-semibold text-[var(--color-text-primary)]">
                {schedule.seniorEngineerName}
              </p>
            </div>
          )}

          <div className="p-3.5 rounded-xl border border-[var(--color-border)] bg-[var(--color-bg)]/50 sm:col-span-2">
            <div className="flex items-center justify-between text-xs text-[var(--color-text-secondary)] mb-1">
              <span className="flex items-center space-x-1.5">
                <MessageSquare className="w-3.5 h-3.5" />
                <span>Remarks & Comment Status</span>
              </span>
              {schedule.remarks && (
                <span className="inline-flex items-center space-x-1 text-[11px] font-semibold">
                  {isAddressed ? (
                    <>
                      <CheckCircle2 className="w-3.5 h-3.5 text-emerald-600" />
                      <span className="text-emerald-600">Addressed</span>
                    </>
                  ) : (
                    <>
                      <AlertCircle className="w-3.5 h-3.5 text-amber-600" />
                      <span className="text-amber-600">{schedule.commentStatus || 'UNADDRESSED'}</span>
                    </>
                  )}
                </span>
              )}
            </div>
            <p className="text-sm text-[var(--color-text-primary)] whitespace-pre-wrap">
              {schedule.remarks || 'No remarks recorded for this schedule.'}
            </p>
          </div>
        </div>
      </div>

      {/* Deployment Diary Section */}
      <div className="p-6 bg-[var(--color-card)] border border-[var(--color-border)] rounded-2xl shadow-sm space-y-4">
        <div className="flex flex-wrap items-center justify-between gap-3 pb-4 border-b border-[var(--color-border)]">
          <div className="flex items-center space-x-2.5">
            <div className="p-2 rounded-xl bg-[var(--color-accent-soft)] text-[var(--color-primary)]">
              <BookOpen className="w-5 h-5" />
            </div>
            <div>
              <h2 className="text-base font-bold text-[var(--color-text-primary)]">
                Deployment Diary
              </h2>
              <p className="text-xs text-[var(--color-text-secondary)]">
                {diaryEntries.length} {diaryEntries.length === 1 ? 'entry' : 'entries'} logged for this deployment
              </p>
            </div>
          </div>

          {canEdit && (
            <Button
              size="sm"
              icon={<Plus className="w-4 h-4" />}
              onClick={() => {
                setFormError(null);
                setModalOpen(true);
              }}
            >
              Add Diary Entry
            </Button>
          )}
        </div>

        {diaryLoading ? (
          <CardSkeleton />
        ) : diaryError ? (
          <ErrorState
            title="Failed to load diary"
            message="Could not fetch deployment diary entries for this schedule."
            onRetry={() => refetchDiary()}
          />
        ) : diaryEntries.length === 0 ? (
          <div className="py-10 text-center text-sm text-[var(--color-text-secondary)]">
            No deployment diary entries have been recorded for this schedule yet.
          </div>
        ) : (
          <div className="space-y-3">
            {diaryEntries.map((item) => (
              <div
                key={item.id}
                className="p-4 rounded-xl border border-[var(--color-border)] bg-[var(--color-bg)]/50 space-y-2"
              >
                <div className="flex items-center justify-between text-xs text-[var(--color-text-secondary)]">
                  <span className="inline-flex items-center space-x-1.5 font-semibold text-[var(--color-primary)]">
                    <Calendar className="w-3.5 h-3.5" />
                    <span>{item.entry_date}</span>
                  </span>
                  {item.created_at && (
                    <span className="inline-flex items-center space-x-1">
                      <Clock className="w-3 h-3" />
                      <span>{new Date(item.created_at).toLocaleDateString()}</span>
                    </span>
                  )}
                </div>
                <p className="text-sm text-[var(--color-text-primary)] whitespace-pre-wrap">
                  {item.entry}
                </p>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Add Diary Entry Modal */}
      <Modal
        isOpen={modalOpen}
        onClose={() => setModalOpen(false)}
        title="Add Deployment Diary Entry"
      >
        <form onSubmit={handleAddDiary} className="space-y-4">
          {formError && (
            <div className="p-3 rounded-lg bg-red-50 border border-red-200 text-xs text-red-700">
              {formError}
            </div>
          )}
          <div>
            <label className="block text-xs font-semibold text-[var(--color-text-primary)] mb-1">
              Entry Date
            </label>
            <input
              type="date"
              value={entryDate}
              onChange={(e) => setEntryDate(e.target.value)}
              className="w-full px-3 py-2 text-sm rounded-lg border border-[var(--color-border)] bg-[var(--color-card)] text-[var(--color-text-primary)]"
              required
            />
          </div>
          <div>
            <label className="block text-xs font-semibold text-[var(--color-text-primary)] mb-1">
              Diary Notes
            </label>
            <textarea
              rows={4}
              value={entryText}
              onChange={(e) => setEntryText(e.target.value)}
              placeholder="Record daily deployment progress, customer feedback, or blockers..."
              className="w-full px-3 py-2 text-sm rounded-lg border border-[var(--color-border)] bg-[var(--color-card)] text-[var(--color-text-primary)]"
              required
            />
          </div>
          <div className="flex justify-end space-x-2 pt-2">
            <Button variant="outline" size="sm" type="button" onClick={() => setModalOpen(false)}>
              Cancel
            </Button>
            <Button size="sm" type="submit" loading={createDiaryMutation.isPending}>
              Save Entry
            </Button>
          </div>
        </form>
      </Modal>
    </div>
  );
};
