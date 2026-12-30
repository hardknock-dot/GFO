import React from 'react';

interface LoadingSkeletonProps {
  rows?: number;
  columns?: number;
}

const blockClass = 'bg-slate-200/80 dark:bg-slate-800 rounded';

export const TableSkeleton: React.FC<LoadingSkeletonProps> = ({ rows = 5, columns = 6 }) => {
  return (
    <div
      style={{
        backgroundColor: 'var(--color-surface-card, #FFFFFF)',
        borderColor: 'var(--color-border, #E2E8F0)',
      }}
      className="w-full animate-pulse space-y-3 p-4 rounded-xl border shadow-[var(--shadow-card)]"
    >
      <div className={`h-9 ${blockClass} w-full mb-3`} />
      {Array.from({ length: rows }).map((_, rIdx) => (
        <div
          key={rIdx}
          style={{ borderColor: 'var(--color-border, #E2E8F0)' }}
          className="flex items-center gap-4 py-3 border-b last:border-b-0"
        >
          {Array.from({ length: columns }).map((_, cIdx) => (
            <div
              key={cIdx}
              className={`h-4 ${blockClass}`}
              style={{ width: `${Math.floor(100 / columns)}%` }}
            />
          ))}
        </div>
      ))}
    </div>
  );
};

export const CardSkeleton: React.FC = () => {
  return (
    <div
      style={{
        backgroundColor: 'var(--color-surface-card, #FFFFFF)',
        borderColor: 'var(--color-border, #E2E8F0)',
      }}
      className="p-5 border rounded-xl animate-pulse space-y-3 shadow-[var(--shadow-card)]"
    >
      <div className="flex justify-between items-center">
        <div className={`h-3.5 ${blockClass} w-1/3`} />
        <div className={`h-8 w-8 ${blockClass} rounded-lg`} />
      </div>
      <div className={`h-7 ${blockClass} w-1/2`} />
      <div className={`h-3 ${blockClass} w-2/3`} />
    </div>
  );
};

export const PageDetailSkeleton: React.FC = () => {
  return (
    <div className="space-y-5 animate-pulse">
      {/* Back button + actions */}
      <div className="flex items-center justify-between gap-3">
        <div className={`h-8 w-36 ${blockClass} rounded-lg`} />
        <div className="flex items-center gap-2">
          <div className={`h-8 w-24 ${blockClass} rounded-lg`} />
          <div className={`h-8 w-28 ${blockClass} rounded-lg`} />
        </div>
      </div>

      {/* Header card */}
      <div
        style={{
          backgroundColor: 'var(--color-surface-card, #FFFFFF)',
          borderColor: 'var(--color-border, #E2E8F0)',
        }}
        className="p-5 rounded-xl border space-y-2.5 shadow-[var(--shadow-card)]"
      >
        <div className={`h-6 ${blockClass} w-1/3`} />
        <div className={`h-3.5 ${blockClass} w-1/2`} />
      </div>

      {/* KPI row */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3.5">
        {Array.from({ length: 4 }).map((_, i) => (
          <CardSkeleton key={i} />
        ))}
      </div>

      {/* Two-column detail section */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        <div
          style={{
            backgroundColor: 'var(--color-surface-card, #FFFFFF)',
            borderColor: 'var(--color-border, #E2E8F0)',
          }}
          className="lg:col-span-2 p-5 rounded-xl border space-y-3 shadow-[var(--shadow-card)]"
        >
          <div className={`h-4 ${blockClass} w-1/4`} />
          {Array.from({ length: 5 }).map((_, i) => (
            <div key={i} className={`h-4 ${blockClass} w-full`} />
          ))}
        </div>
        <div
          style={{
            backgroundColor: 'var(--color-surface-card, #FFFFFF)',
            borderColor: 'var(--color-border, #E2E8F0)',
          }}
          className="p-5 rounded-xl border space-y-3 shadow-[var(--shadow-card)]"
        >
          <div className={`h-4 ${blockClass} w-2/5`} />
          {Array.from({ length: 4 }).map((_, i) => (
            <div key={i} className={`h-4 ${blockClass} w-5/6`} />
          ))}
        </div>
      </div>
    </div>
  );
};

export const DashboardSkeleton: React.FC = () => {
  return (
    <div className="space-y-5 animate-pulse">
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3.5">
        {Array.from({ length: 4 }).map((_, i) => (
          <CardSkeleton key={i} />
        ))}
      </div>
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        <div
          style={{
            backgroundColor: 'var(--color-surface-card, #FFFFFF)',
            borderColor: 'var(--color-border, #E2E8F0)',
          }}
          className="lg:col-span-2 h-72 p-5 rounded-xl border shadow-[var(--shadow-card)] flex flex-col justify-between"
        >
          <div className={`h-4 ${blockClass} w-1/3`} />
          <div className={`h-52 ${blockClass} w-full`} />
        </div>
        <div
          style={{
            backgroundColor: 'var(--color-surface-card, #FFFFFF)',
            borderColor: 'var(--color-border, #E2E8F0)',
          }}
          className="h-72 p-5 rounded-xl border shadow-[var(--shadow-card)] flex flex-col justify-between"
        >
          <div className={`h-4 ${blockClass} w-1/2`} />
          <div className={`h-44 ${blockClass} w-44 rounded-full mx-auto`} />
        </div>
      </div>
      <TableSkeleton rows={5} columns={6} />
    </div>
  );
};
