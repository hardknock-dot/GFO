import React from 'react';
import type { AssessmentStatus, RagClassification, TrainingStatus } from '../../services/training';

export const RagBadge: React.FC<{ rag?: RagClassification | string | null }> = ({ rag }) => {
  if (!rag) return <span className="text-xs text-[var(--color-text-secondary)]">—</span>;
  const upper = rag.toUpperCase();
  const styles =
    upper === 'GREEN'
      ? 'bg-emerald-50 text-emerald-700 border-emerald-200'
      : upper === 'AMBER'
        ? 'bg-amber-50 text-amber-800 border-amber-200'
        : 'bg-red-50 text-[#BE1727] border-red-200';
  return (
    <span className={`inline-flex items-center px-2 py-0.5 rounded-md text-[11px] font-semibold border ${styles}`}>
      {upper}
    </span>
  );
};

export const AssessmentStatusBadge: React.FC<{ status?: AssessmentStatus | string | null }> = ({ status }) => {
  const s = (status || 'DRAFT').toUpperCase();
  const styles =
    s === 'APPROVED'
      ? 'bg-emerald-50 text-emerald-700 border-emerald-200'
      : s === 'SUBMITTED'
        ? 'bg-sky-50 text-sky-700 border-sky-200'
        : s === 'RETURNED'
          ? 'bg-amber-50 text-amber-800 border-amber-200'
          : 'bg-slate-100 text-slate-700 border-slate-200';
  return (
    <span className={`inline-flex items-center px-2 py-0.5 rounded-md text-[11px] font-medium border ${styles}`}>
      {s}
    </span>
  );
};

export const TrainingStatusBadge: React.FC<{ status?: TrainingStatus | string | null }> = ({ status }) => {
  const s = (status || 'NOT_STARTED').toUpperCase();
  const label = s.replace(/_/g, ' ');
  const styles =
    s === 'COMPLETED'
      ? 'bg-emerald-50 text-emerald-700 border-emerald-200'
      : s === 'IN_PROGRESS'
        ? 'bg-sky-50 text-sky-700 border-sky-200'
        : s === 'ON_HOLD'
          ? 'bg-amber-50 text-amber-800 border-amber-200'
          : 'bg-slate-100 text-slate-700 border-slate-200';
  return (
    <span className={`inline-flex items-center px-2 py-0.5 rounded-md text-[11px] font-medium border ${styles}`}>
      {label}
    </span>
  );
};

