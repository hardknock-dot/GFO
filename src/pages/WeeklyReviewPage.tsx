import React, { useState } from 'react';
import { useWeeklyReview } from '../hooks/useWeeklyReview';
import { useTierProgressionTasks, useReviewTierProgression } from '../hooks/useTierProgression';
import { isValidUUID } from '../services/tierProgression';
import { PageHeader } from '../components/layout/PageHeader';
import { Button } from '../components/forms/Button';
import { Modal } from '../components/forms/Modal';
import { CardSkeleton } from '../components/common/LoadingSkeleton';
import {
  CalendarCheck,
  ChevronLeft,
  ChevronRight,
  AlertTriangle,
  Clock,
  Award,
  CheckCircle2,
  ExternalLink,
  MessageSquare,
  Plane,
  FileCheck,
  Building2,
  Calendar,
  ShieldAlert,
  ArrowRight,
  TrendingUp,
} from 'lucide-react';
import { useNavigate } from 'react-router-dom';
import type { ReviewTask } from '../types';

export const WeeklyReviewPage: React.FC = () => {
  const navigate = useNavigate();

  // Week start calculation (default to Monday of current week)
  const getMonday = (d: Date) => {
    const date = new Date(d);
    const day = date.getDay();
    const diff = date.getDate() - day + (day === 0 ? -6 : 1);
    return new Date(date.setDate(diff)).toISOString().split('T')[0];
  };

  const [currentWeekStart, setCurrentWeekStart] = useState<string>(() => getMonday(new Date()));
  const { data: weeklyData, isLoading, refetch } = useWeeklyReview(currentWeekStart);

  // Tier Progression tasks
  const { data: tierTasks = [], refetch: refetchTierTasks } = useTierProgressionTasks('PENDING');
  const reviewMutation = useReviewTierProgression();

  // Tier Progression Review Modal State
  const [selectedTask, setSelectedTask] = useState<ReviewTask | null>(null);
  const [reviewAction, setReviewAction] = useState<'APPROVE' | 'REJECT' | 'DEFER' | null>(null);
  const [reviewNotes, setReviewNotes] = useState('');
  const [isReviewModalOpen, setIsReviewModalOpen] = useState(false);
  const [reviewSuccessMsg, setReviewSuccessMsg] = useState<string | null>(null);
  const [reviewErrorMsg, setReviewErrorMsg] = useState<string | null>(null);

  const handleWeekChange = (offsetWeeks: number) => {
    const cur = new Date(currentWeekStart);
    cur.setDate(cur.getDate() + offsetWeeks * 7);
    setCurrentWeekStart(cur.toISOString().split('T')[0]);
  };

  const handleOpenReviewModal = (task: ReviewTask, action: 'APPROVE' | 'REJECT' | 'DEFER') => {
    setSelectedTask(task);
    setReviewAction(action);
    setReviewNotes('');
    setReviewSuccessMsg(null);
    setReviewErrorMsg(null);
    setIsReviewModalOpen(true);
  };

  const handleExecuteReview = () => {
    if (!selectedTask) {
      setReviewErrorMsg('No review task selected.');
      return;
    }
    if (!reviewAction) {
      setReviewErrorMsg('Please select a review decision (Approve, Reject, or Defer).');
      return;
    }
    const actualTaskId = selectedTask.id || selectedTask.task_id;
    if (!actualTaskId || typeof actualTaskId !== 'string' || !actualTaskId.trim()) {
      setReviewErrorMsg('Task ID is missing. Cannot submit review.');
      return;
    }
    if (!isValidUUID(actualTaskId)) {
      setReviewErrorMsg(`Invalid Task ID format: "${actualTaskId}". Must be a valid UUID.`);
      return;
    }
    setReviewErrorMsg(null);
    reviewMutation.mutate(
      {
        taskId: actualTaskId,
        action: reviewAction,
        reviewNotes: reviewNotes.trim() || undefined,
      },
      {
        onSuccess: () => {
          setReviewSuccessMsg(`Review successfully recorded: ${reviewAction}`);
          setTimeout(() => {
            setIsReviewModalOpen(false);
            setReviewSuccessMsg(null);
            refetch();
            refetchTierTasks();
          }, 1000);
        },
        onError: (err: any) => {
          const msg = err.message || err.details?.detail || 'Failed to submit review decision.';
          setReviewErrorMsg(msg);
        },
      }
    );
  };

  const kpis = weeklyData?.kpis;
  const missingFeedback = weeklyData?.missing_feedback || [];
  const overdueActions = weeklyData?.overdue_actions || [];

  const renderActionIcon = (actionType?: string) => {
    const norm = (actionType || '').trim().toLowerCase();
    switch (norm) {
      case 'unaddressed_remark':
      case 'schedule_remark_unaddressed':
        return <MessageSquare className="w-4 h-4 text-amber-500" />;
      case 'unbooked_travel':
        return <Plane className="w-4 h-4 text-sky-500" />;
      case 'expiring_permit':
      case 'expiring_visa':
        return <FileCheck className="w-4 h-4 text-rose-500" />;
      case 'pending_request':
      case 'pending_deletion':
        return <AlertTriangle className="w-4 h-4 text-indigo-500" />;
      default:
        return <Clock className="w-4 h-4 text-slate-500" />;
    }
  };

  return (
    <div className="space-y-6">
      {/* Page Header with Week Navigation */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <PageHeader
          title="Operational Weekly Review"
          subtitle="Mandatory weekly compliance review: missing feedback, operational bottlenecks & tier progressions."
        />

        <div className="flex items-center space-x-2 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-xl p-1.5 shadow-xs">
          <Button
            size="sm"
            variant="outline"
            onClick={() => handleWeekChange(-1)}
            icon={<ChevronLeft className="w-4 h-4" />}
            title="Previous Week"
          />
          <div className="px-3 py-1 text-xs font-bold text-slate-700 dark:text-slate-200 flex items-center space-x-2">
            <Calendar className="w-3.5 h-3.5 text-slate-400" />
            <span>Week of {currentWeekStart}</span>
          </div>
          <Button
            size="sm"
            variant="outline"
            onClick={() => handleWeekChange(1)}
            icon={<ChevronRight className="w-4 h-4" />}
            title="Next Week"
          />
          <Button
            size="sm"
            variant="outline"
            onClick={() => setCurrentWeekStart(getMonday(new Date()))}
          >
            Current Week
          </Button>
        </div>
      </div>

      {/* KPI Cards */}
      {isLoading ? (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <CardSkeleton />
          <CardSkeleton />
          <CardSkeleton />
          <CardSkeleton />
        </div>
      ) : (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          {/* Health Score */}
          <div className="p-5 bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 rounded-2xl shadow-xs space-y-2">
            <div className="flex items-center justify-between text-xs font-semibold text-slate-500">
              <span>Compliance Health Score</span>
              <TrendingUp className="w-4 h-4 text-emerald-500" />
            </div>
            <div className="flex items-baseline space-x-2">
              <span className={`text-3xl font-black ${
                (kpis?.compliance_health_score || 100) >= 85
                  ? 'text-emerald-600 dark:text-emerald-400'
                  : (kpis?.compliance_health_score || 100) >= 65
                  ? 'text-amber-600 dark:text-amber-400'
                  : 'text-rose-600 dark:text-rose-400'
              }`}>
                {kpis?.compliance_health_score ?? 100}%
              </span>
              <span className="text-xs text-slate-400">target &gt;= 90%</span>
            </div>
            <div className="w-full bg-slate-100 dark:bg-slate-800 rounded-full h-1.5 overflow-hidden">
              <div
                className={`h-full rounded-full transition-all duration-500 ${
                  (kpis?.compliance_health_score || 100) >= 85
                    ? 'bg-emerald-500'
                    : (kpis?.compliance_health_score || 100) >= 65
                    ? 'bg-amber-500'
                    : 'bg-rose-500'
                }`}
                style={{ width: `${kpis?.compliance_health_score ?? 100}%` }}
              />
            </div>
          </div>

          {/* Missing Feedback */}
          <div className="p-5 bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 rounded-2xl shadow-xs space-y-2">
            <div className="flex items-center justify-between text-xs font-semibold text-slate-500">
              <span>Missing Deploy Feedback</span>
              <AlertTriangle className="w-4 h-4 text-amber-500" />
            </div>
            <div className="flex items-baseline space-x-2">
              <span className="text-3xl font-black text-slate-900 dark:text-white">
                {kpis?.missing_feedback_count ?? 0}
              </span>
              <span className="text-xs text-slate-400">completed deployments</span>
            </div>
            <p className="text-[11px] text-amber-600 dark:text-amber-400 font-medium">
              Requires customer evaluation
            </p>
          </div>

          {/* Overdue Actions */}
          <div className="p-5 bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 rounded-2xl shadow-xs space-y-2">
            <div className="flex items-center justify-between text-xs font-semibold text-slate-500">
              <span>Overdue Actions</span>
              <Clock className="w-4 h-4 text-rose-500" />
            </div>
            <div className="flex items-baseline space-x-2">
              <span className="text-3xl font-black text-slate-900 dark:text-white">
                {kpis?.overdue_actions_count ?? 0}
              </span>
              <span className="text-xs text-slate-400">pending resolution</span>
            </div>
            <p className="text-[11px] text-rose-600 dark:text-rose-400 font-medium">
              Remarks, flights &amp; permits
            </p>
          </div>

          {/* Tier Tasks */}
          <div className="p-5 bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 rounded-2xl shadow-xs space-y-2">
            <div className="flex items-center justify-between text-xs font-semibold text-slate-500">
              <span>Tier Review Tasks</span>
              <Award className="w-4 h-4 text-indigo-500" />
            </div>
            <div className="flex items-baseline space-x-2">
              <span className="text-3xl font-black text-slate-900 dark:text-white">
                {tierTasks.length}
              </span>
              <span className="text-xs text-slate-400">engineers eligible</span>
            </div>
            <p className="text-[11px] text-indigo-600 dark:text-indigo-400 font-medium">
              Manager sign-off required
            </p>
          </div>
        </div>
      )}

      {/* SECTION 1: Tier Progression Review Tasks */}
      <div className="bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 rounded-2xl p-6 shadow-xs space-y-4">
        <div className="flex items-center justify-between">
          <div>
            <h3 className="text-base font-bold text-slate-900 dark:text-white flex items-center space-x-2">
              <Award className="w-5 h-5 text-indigo-600" />
              <span>Automated Tier Progression Reviews</span>
            </h3>
            <p className="text-xs text-slate-500 dark:text-slate-400">
              Engineers who satisfy multi-factor progression criteria (tenure, tool certifications, feedback score &amp; deployments) generate a review task for manager evaluation.
            </p>
          </div>
          <span className="px-2.5 py-1 text-xs font-bold rounded-full bg-indigo-50 dark:bg-indigo-950/60 text-indigo-700 dark:text-indigo-300 border border-indigo-200 dark:border-indigo-800">
            {tierTasks.length} Pending
          </span>
        </div>

        {tierTasks.length === 0 ? (
          <div className="p-6 text-center text-xs text-slate-400 bg-slate-50 dark:bg-slate-800/40 rounded-xl">
            No pending tier progression tasks. All eligible engineer promotions have been evaluated.
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {tierTasks.map((task) => (
              <div
                key={task.id}
                className="p-4 bg-slate-50 dark:bg-slate-800/40 border border-slate-200 dark:border-slate-700/80 rounded-xl space-y-3"
              >
                <div className="flex items-start justify-between">
                  <div>
                    <h4 className="text-sm font-bold text-slate-900 dark:text-white">
                      {task.engineer_name}
                    </h4>
                    <p className="text-xs text-slate-500 dark:text-slate-400">
                      Task ID: {task.id.slice(0, 8)} • Triggered {new Date(task.created_at).toLocaleDateString()}
                    </p>
                  </div>
                  <span className="px-2 py-0.5 text-[10px] font-bold rounded bg-amber-100 text-amber-800 border border-amber-200">
                    {task.status}
                  </span>
                </div>

                <div className="flex items-center space-x-2 text-xs font-medium bg-white dark:bg-slate-900/60 p-2.5 rounded-lg border border-slate-200/80 dark:border-slate-800">
                  <span className="text-slate-600 dark:text-slate-300 font-semibold">{task.current_tier}</span>
                  <ArrowRight className="w-4 h-4 text-indigo-500 flex-shrink-0" />
                  <span className="text-indigo-600 dark:text-indigo-400 font-bold">{task.target_tier}</span>
                </div>

                {task.metadata?.criteria_breakdown && (
                  <div className="grid grid-cols-2 gap-2 text-[11px] text-slate-600 dark:text-slate-400">
                    <div>
                      Tenure: <span className="font-semibold text-slate-800 dark:text-slate-200">{task.metadata.criteria_breakdown.tenure_years?.toFixed(1) || 0} yrs</span> (req: {task.metadata.criteria_breakdown.required_tenure || 0})
                    </div>
                    <div>
                      Feedback: <span className="font-semibold text-slate-800 dark:text-slate-200">{task.metadata.criteria_breakdown.avg_feedback_score || 'N/A'}</span> (req: &gt;= {task.metadata.criteria_breakdown.required_feedback || 0})
                    </div>
                    <div>
                      Certs: <span className="font-semibold text-slate-800 dark:text-slate-200">{task.metadata.criteria_breakdown.certified_skills || 0}</span> (req: &gt;= {task.metadata.criteria_breakdown.required_certs || 0})
                    </div>
                    <div>
                      Deployments: <span className="font-semibold text-slate-800 dark:text-slate-200">{task.metadata.criteria_breakdown.completed_schedules || 0}</span> (req: &gt;= {task.metadata.criteria_breakdown.required_deployments || 0})
                    </div>
                  </div>
                )}

                <div className="flex items-center justify-end space-x-2 pt-2 border-t border-slate-200 dark:border-slate-700/60">
                  <Button
                    size="sm"
                    variant="outline"
                    onClick={() => handleOpenReviewModal(task, 'DEFER')}
                  >
                    Defer
                  </Button>
                  <Button
                    size="sm"
                    variant="outline"
                    onClick={() => handleOpenReviewModal(task, 'REJECT')}
                  >
                    Reject
                  </Button>
                  <Button
                    size="sm"
                    onClick={() => handleOpenReviewModal(task, 'APPROVE')}
                    icon={<CheckCircle2 className="w-3.5 h-3.5" />}
                  >
                    Approve Promotion
                  </Button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* SECTION 2: Missing Feedback in Completed Deployments */}
      <div className="bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 rounded-2xl p-6 shadow-xs space-y-4">
        <div className="flex items-center justify-between">
          <div>
            <h3 className="text-base font-bold text-slate-900 dark:text-white flex items-center space-x-2">
              <CalendarCheck className="w-5 h-5 text-amber-500" />
              <span>Completed Deployments Missing Feedback</span>
            </h3>
            <p className="text-xs text-slate-500 dark:text-slate-400">
              Deployments marked as Completed that lack formal performance evaluation and customer ratings.
            </p>
          </div>
          <span className="px-2.5 py-1 text-xs font-bold rounded-full bg-amber-50 dark:bg-amber-950/60 text-amber-700 dark:text-amber-300 border border-amber-200 dark:border-amber-800">
            {missingFeedback.length} Missing
          </span>
        </div>

        {missingFeedback.length === 0 ? (
          <div className="p-6 text-center text-xs text-slate-400 bg-slate-50 dark:bg-slate-800/40 rounded-xl">
            All completed deployments have recorded feedback. Excellent operational tracking!
          </div>
        ) : (
          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs">
              <thead className="bg-slate-50 dark:bg-slate-800/60 text-slate-500 uppercase tracking-wider text-[10px] border-b border-slate-200 dark:border-slate-800">
                <tr>
                  <th className="py-2.5 px-3">Engineer</th>
                  <th className="py-2.5 px-3">Customer Fab / Site</th>
                  <th className="py-2.5 px-3">Start Date</th>
                  <th className="py-2.5 px-3">End Date</th>
                  <th className="py-2.5 px-3">Days Overdue</th>
                  <th className="py-2.5 px-3 text-right">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 dark:divide-slate-800/60">
                {missingFeedback.map((item) => (
                  <tr key={item.schedule_id} className="hover:bg-slate-50/50 dark:hover:bg-slate-800/30 transition-colors">
                    <td className="py-3 px-3 font-semibold text-slate-900 dark:text-white">
                      {item.engineer_name}
                    </td>
                    <td className="py-3 px-3 text-slate-600 dark:text-slate-300">
                      <div className="flex items-center space-x-1.5">
                        <Building2 className="w-3.5 h-3.5 text-slate-400" />
                        <span>{item.customer || item.customer_fab || item.fab_site || 'N/A'}</span>
                      </div>
                    </td>
                    <td className="py-3 px-3 text-slate-500">{item.start_date || '—'}</td>
                    <td className="py-3 px-3 text-slate-500">{item.end_date || '—'}</td>
                    <td className="py-3 px-3">
                      <span className={`px-2 py-0.5 rounded text-[11px] font-semibold ${
                        item.days_overdue > 14
                          ? 'bg-rose-100 text-rose-800 border border-rose-200'
                          : 'bg-amber-100 text-amber-800 border border-amber-200'
                      }`}>
                        {item.days_overdue} days
                      </span>
                    </td>
                    <td className="py-3 px-3 text-right">
                      <Button
                        size="sm"
                        variant="outline"
                        onClick={() => navigate(`/engineers/${item.engineer_id}?tab=performance`)}
                        icon={<ExternalLink className="w-3.5 h-3.5 text-indigo-500" />}
                      >
                        Add Evaluation
                      </Button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>

      {/* SECTION 3: Overdue Actions & Pending Blockers */}
      <div className="bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 rounded-2xl p-6 shadow-xs space-y-4">
        <div className="flex items-center justify-between">
          <div>
            <h3 className="text-base font-bold text-slate-900 dark:text-white flex items-center space-x-2">
              <ShieldAlert className="w-5 h-5 text-rose-500" />
              <span>Overdue Actions &amp; Operational Reminders</span>
            </h3>
            <p className="text-xs text-slate-500 dark:text-slate-400">
              Unaddressed engineer remarks (&gt; 3 days), unbooked flights for upcoming deployments, expiring permits, and pending deletion approvals.
            </p>
          </div>
          <span className="px-2.5 py-1 text-xs font-bold rounded-full bg-rose-50 dark:bg-rose-950/60 text-rose-700 dark:text-rose-300 border border-rose-200 dark:border-rose-800">
            {overdueActions.length} Pending
          </span>
        </div>

        {overdueActions.length === 0 ? (
          <div className="p-6 text-center text-xs text-slate-400 bg-slate-50 dark:bg-slate-800/40 rounded-xl">
            No overdue actions or operational blockers found. All systems up to date.
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
            {overdueActions.map((action) => (
              <div
                key={action.id}
                className="p-3.5 rounded-xl border bg-slate-50/60 dark:bg-slate-800/40 border-slate-200 dark:border-slate-800 flex items-start space-x-3"
              >
                <div className="p-2 rounded-lg bg-white dark:bg-slate-700 shadow-2xs mt-0.5">
                  {renderActionIcon(action.action_type)}
                </div>
                <div className="flex-1 space-y-1">
                  <div className="flex items-center justify-between">
                    <span className="font-bold text-slate-900 dark:text-white">{action.title}</span>
                    <span className="px-1.5 py-0.5 rounded text-[10px] font-bold bg-rose-100 text-rose-800">
                      {action.days_overdue}d overdue
                    </span>
                  </div>
                  <p className="text-slate-500 dark:text-slate-400 text-[11px]">{action.description}</p>
                  <p className="text-slate-400 text-[10px]">
                    Engineer: <span className="font-semibold text-slate-600 dark:text-slate-300">{action.engineer_name}</span>
                  </p>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Tier Progression Review Modal */}
      <Modal
        isOpen={isReviewModalOpen}
        onClose={() => setIsReviewModalOpen(false)}
        title={`Review Tier Progression: ${selectedTask?.engineer_name}`}
        subtitle={`Decision: ${reviewAction} promotion to ${selectedTask?.target_tier}`}
      >
        <div className="space-y-4">
          {reviewErrorMsg && (
            <div className="p-3 rounded-lg bg-rose-50 border border-rose-200 text-rose-600 text-xs">
              {reviewErrorMsg}
            </div>
          )}
          {reviewSuccessMsg && (
            <div className="p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-600 text-xs">
              {reviewSuccessMsg}
            </div>
          )}

          <div className="p-3.5 bg-slate-50 dark:bg-slate-800/40 rounded-xl border border-slate-200 dark:border-slate-800 text-xs space-y-2">
            <div className="flex justify-between">
              <span className="text-slate-500">Target Level:</span>
              <span className="font-bold text-indigo-600">{selectedTask?.target_tier}</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-500">Current Level:</span>
              <span className="font-semibold text-slate-800 dark:text-slate-200">{selectedTask?.current_tier}</span>
            </div>
          </div>

          <div className="space-y-1">
            <label className="text-xs font-semibold text-slate-700 dark:text-slate-300">
              Reviewer Notes / Justification:
            </label>
            <textarea
              className="w-full px-3 py-2 text-xs rounded-lg border border-slate-300 dark:border-slate-700 bg-white dark:bg-slate-900 focus:outline-hidden focus:ring-2 focus:ring-indigo-500"
              rows={3}
              placeholder="Provide comments regarding skill evaluation, mentorship readiness, and customer feedback..."
              value={reviewNotes}
              onChange={(e) => setReviewNotes(e.target.value)}
            />
          </div>

          <div className="flex items-center justify-end space-x-2 pt-2">
            <Button
              variant="outline"
              size="sm"
              onClick={() => setIsReviewModalOpen(false)}
            >
              Cancel
            </Button>
            <Button
              size="sm"
              onClick={handleExecuteReview}
              disabled={reviewMutation.isPending}
            >
              {reviewMutation.isPending ? 'Recording...' : `Confirm ${reviewAction}`}
            </Button>
          </div>
        </div>
      </Modal>
    </div>
  );
};
