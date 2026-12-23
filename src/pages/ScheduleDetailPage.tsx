import React, { useMemo } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import {
  ArrowLeft,
  Calendar,
  MapPin,
  Building2,
  User,
  Clock,
  ShieldCheck,
  FileText,
  BookOpen,
  Layers,
  MessageSquare,
} from 'lucide-react';
import { getScheduleById, getShiftTypeLabel } from '../services/schedule';
import { useDeploymentDiaries } from '../hooks/useDeploymentDiary';
import { CardSkeleton } from '../components/common/LoadingSkeleton';
import { ErrorState } from '../components/common/ErrorState';
import { Button } from '../components/forms/Button';

export const ScheduleDetailPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();

  const {
    data: schedule,
    isLoading: isScheduleLoading,
    isError: isScheduleError,
    refetch: refetchSchedule,
  } = useQuery({
    queryKey: ['schedule', id],
    queryFn: () => getScheduleById(id!),
    enabled: Boolean(id),
  });

  const {
    data: diaryResponse,
    isLoading: isDiaryLoading,
    isError: isDiaryError,
    refetch: refetchDiary,
  } = useDeploymentDiaries({
    schedule_id: id,
    page: 1,
    page_size: 100,
  });

  const diaryEntries = useMemo(() => {
    const items = diaryResponse?.items || [];
    return [...items].sort((a, b) => (b.entry_date || '').localeCompare(a.entry_date || ''));
  }, [diaryResponse]);

  if (isScheduleLoading) {
    return (
      <div className="space-y-6">
        <CardSkeleton />
        <CardSkeleton />
      </div>
    );
  }

  if (isScheduleError || !schedule) {
    return (
      <div className="space-y-4">
        <Button variant="outline" size="sm" icon={<ArrowLeft className="w-4 h-4" />} onClick={() => navigate(-1)}>
          Back
        </Button>
        <ErrorState
          title="Schedule Not Found"
          message="We couldn't load the details for this deployment schedule."
          onRetry={() => refetchSchedule()}
        />
      </div>
    );
  }

  const statusBadgeClass =
    schedule.scheduleStatus === 'Confirmed' || schedule.scheduleStatus === 'Active'
      ? 'bg-emerald-50 text-emerald-700 border-emerald-200 dark:bg-emerald-900/30 dark:text-emerald-300 dark:border-emerald-800'
      : schedule.scheduleStatus === 'Completed'
        ? 'bg-slate-100 text-slate-700 border-slate-200 dark:bg-slate-800 dark:text-slate-300 dark:border-slate-700'
        : schedule.scheduleStatus === 'Cancelled'
          ? 'bg-rose-50 text-rose-700 border-rose-200 dark:bg-rose-900/30 dark:text-rose-300 dark:border-rose-800'
          : 'bg-sky-50 text-sky-700 border-sky-200 dark:bg-sky-900/30 dark:text-sky-300 dark:border-sky-800';

  return (
    <div className="space-y-6 pb-8">
      {/* Top Bar */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div className="flex items-center gap-3">
          <Button
            variant="outline"
            size="sm"
            icon={<ArrowLeft className="w-4 h-4" />}
            onClick={() => navigate(-1)}
          >
            Back
          </Button>
          <div>
            <div className="flex items-center gap-2.5 flex-wrap">
              <h1 className="text-xl font-bold text-slate-900 dark:text-white">
                {schedule.fabSite || schedule.siteLocation || schedule.supportType || 'Deployment Details'}
              </h1>
              <span className={`px-2.5 py-0.5 rounded-full text-xs font-semibold border ${statusBadgeClass}`}>
                {schedule.scheduleStatus || 'Upcoming'}
              </span>
            </div>
            <p className="text-xs text-slate-500 dark:text-slate-400 mt-0.5">
              Schedule ID: <span className="font-mono">{schedule.id}</span>
            </p>
          </div>
        </div>
      </div>

      {/* Deployment Details Card */}
      <div className="bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 rounded-xl shadow-sm p-6 space-y-6">
        <div className="flex items-center justify-between border-b border-slate-100 dark:border-slate-800 pb-3">
          <h2 className="text-sm font-bold text-slate-900 dark:text-white uppercase tracking-wider">
            Deployment Details
          </h2>
          {schedule.engineerId && (
            <button
              type="button"
              onClick={() => navigate(`/engineers/${schedule.engineerId}`)}
              className="text-xs font-medium text-indigo-600 dark:text-indigo-400 hover:underline"
            >
              View Engineer Profile →
            </button>
          )}
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5">
          <div className="flex items-start gap-3">
            <User className="w-4 h-4 text-slate-400 mt-0.5 shrink-0" />
            <div>
              <p className="text-xs text-slate-500 dark:text-slate-400">Engineer</p>
              <p className="text-sm font-semibold text-slate-900 dark:text-white">
                {schedule.engineerName || '—'}
              </p>
              {schedule.engineerOrbitId && (
                <p className="text-xs text-slate-500 dark:text-slate-400">
                  Orbit ID: {schedule.engineerOrbitId}
                </p>
              )}
            </div>
          </div>

          <div className="flex items-start gap-3">
            <User className="w-4 h-4 text-slate-400 mt-0.5 shrink-0" />
            <div>
              <p className="text-xs text-slate-500 dark:text-slate-400">Senior Engineer</p>
              <p className="text-sm font-semibold text-slate-900 dark:text-white">
                {schedule.senior_engineer_name || '—'}
              </p>
              {schedule.senior_engineer_orbit_id && (
                <p className="text-xs text-slate-500 dark:text-slate-400">
                  Orbit ID: {schedule.senior_engineer_orbit_id}
                </p>
              )}
            </div>
          </div>

          <div className="flex items-start gap-3">
            <Building2 className="w-4 h-4 text-slate-400 mt-0.5 shrink-0" />
            <div>
              <p className="text-xs text-slate-500 dark:text-slate-400">Support Type</p>
              <p className="text-sm font-semibold text-slate-900 dark:text-white">
                {schedule.supportType || '—'}
              </p>
            </div>
          </div>

          <div className="flex items-start gap-3">
            <MapPin className="w-4 h-4 text-slate-400 mt-0.5 shrink-0" />
            <div>
              <p className="text-xs text-slate-500 dark:text-slate-400">Location</p>
              <p className="text-sm font-semibold text-slate-900 dark:text-white">
                {[schedule.fabSite, schedule.fabCity, schedule.country].filter(Boolean).join(', ') || '—'}
              </p>
            </div>
          </div>

          <div className="flex items-start gap-3">
            <Calendar className="w-4 h-4 text-slate-400 mt-0.5 shrink-0" />
            <div>
              <p className="text-xs text-slate-500 dark:text-slate-400">Deployment Dates</p>
              <p className="text-sm font-semibold text-slate-900 dark:text-white">
                {schedule.startDate || '—'} → {schedule.endDate || 'Ongoing'}
              </p>
            </div>
          </div>

          <div className="flex items-start gap-3">
            <Clock className="w-4 h-4 text-slate-400 mt-0.5 shrink-0" />
            <div>
              <p className="text-xs text-slate-500 dark:text-slate-400">Shift Type</p>
              <p className="text-sm font-semibold text-slate-900 dark:text-white">
                {getShiftTypeLabel(schedule.shiftType)}
              </p>
            </div>
          </div>

          <div className="flex items-start gap-3">
            <Layers className="w-4 h-4 text-slate-400 mt-0.5 shrink-0" />
            <div>
              <p className="text-xs text-slate-500 dark:text-slate-400">Wafer Size</p>
              <p className="text-sm font-semibold text-slate-900 dark:text-white">
                {schedule.waferSize || '—'}
              </p>
            </div>
          </div>

          <div className="flex items-start gap-3">
            <ShieldCheck className="w-4 h-4 text-slate-400 mt-0.5 shrink-0" />
            <div>
              <p className="text-xs text-slate-500 dark:text-slate-400">Travel Insurance End Date</p>
              <p className="text-sm font-semibold text-slate-900 dark:text-white">
                {schedule.travelInsuranceEndDate || '—'}
              </p>
            </div>
          </div>

          <div className="flex items-start gap-3">
            <MessageSquare className="w-4 h-4 text-slate-400 mt-0.5 shrink-0" />
            <div>
              <p className="text-xs text-slate-500 dark:text-slate-400">Comment Status</p>
              <p className="text-sm font-semibold text-slate-900 dark:text-white">
                {schedule.commentStatus || '—'}
              </p>
            </div>
          </div>
        </div>

        {schedule.remarks && (
          <div className="pt-4 border-t border-slate-100 dark:border-slate-800 flex items-start gap-3">
            <FileText className="w-4 h-4 text-slate-400 mt-0.5 shrink-0" />
            <div>
              <p className="text-xs text-slate-500 dark:text-slate-400 mb-1">Remarks</p>
              <p className="text-sm text-slate-700 dark:text-slate-300 whitespace-pre-wrap">
                {schedule.remarks}
              </p>
            </div>
          </div>
        )}
      </div>

      {/* Deployment Diary Section */}
      <div className="bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 rounded-xl shadow-sm p-6 space-y-4">
        <div className="flex items-center justify-between border-b border-slate-100 dark:border-slate-800 pb-3">
          <div className="flex items-center gap-2">
            <BookOpen className="w-4 h-4 text-emerald-600 dark:text-emerald-400" />
            <h2 className="text-sm font-bold text-slate-900 dark:text-white uppercase tracking-wider">
              Deployment Diary
            </h2>
          </div>
          <span className="text-xs text-slate-500 dark:text-slate-400">
            {diaryEntries.length} {diaryEntries.length === 1 ? 'entry' : 'entries'}
          </span>
        </div>

        {isDiaryLoading ? (
          <CardSkeleton />
        ) : isDiaryError ? (
          <ErrorState
            title="Failed to load deployment diary"
            message="Could not fetch diary entries for this schedule."
            onRetry={() => refetchDiary()}
          />
        ) : diaryEntries.length === 0 ? (
          <div className="text-center py-10 text-sm text-slate-500 dark:text-slate-400">
            No deployment diary entries recorded for this schedule yet.
          </div>
        ) : (
          <div className="space-y-3">
            {diaryEntries.map((entry) => (
              <div
                key={entry.id}
                className="p-4 rounded-lg border border-slate-200/80 dark:border-slate-800 bg-slate-50/70 dark:bg-slate-800/40 space-y-2"
              >
                <div className="flex items-center justify-between gap-2 flex-wrap">
                  <div className="flex items-center gap-2 text-xs font-semibold text-slate-700 dark:text-slate-200">
                    <Calendar className="w-3.5 h-3.5 text-emerald-600 dark:text-emerald-400" />
                    <span>{entry.entry_date}</span>
                  </div>
                  {entry.engineer_name && (
                    <span className="text-xs text-slate-500 dark:text-slate-400">
                      {entry.engineer_name}
                    </span>
                  )}
                </div>
                <p className="text-sm text-slate-800 dark:text-slate-200 whitespace-pre-wrap">
                  {entry.entry}
                </p>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

