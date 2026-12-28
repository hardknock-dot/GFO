import React, { useState } from 'react';
import { ArrowUpDown, ArrowUp, ArrowDown, ChevronLeft, ChevronRight } from 'lucide-react';
import { TableSkeleton } from './LoadingSkeleton';
import { EmptyState } from './EmptyState';
import { ErrorState } from './ErrorState';

export interface Column<T> {
  key: string;
  header: string;
  render?: (item: T, index: number) => React.ReactNode;
  sortable?: boolean;
  sortFn?: (a: T, b: T) => number;
  width?: string;
  align?: 'left' | 'center' | 'right';
}

interface TableProps<T> {
  columns: Column<T>[];
  data: T[];
  isLoading?: boolean;
  isError?: boolean;
  onRetry?: () => void;
  emptyTitle?: string;
  emptyDescription?: string;
  onRowClick?: (item: T) => void;
  pageSize?: number;
  hidePagination?: boolean;
  rowClassName?: (item: T) => string;
  sortKey?: string | null;
  sortDirection?: 'asc' | 'desc';
  onSortChange?: (key: string | null, direction: 'asc' | 'desc') => void;
}

export function Table<T extends { id?: string | number }>({
  columns,
  data,
  isLoading = false,
  isError = false,
  onRetry,
  emptyTitle = 'No Records Found',
  emptyDescription = 'There are no entries available for display in this view.',
  onRowClick,
  pageSize = 10,
  hidePagination = false,
  rowClassName,
  sortKey: controlledSortKey,
  sortDirection: controlledSortDirection,
  onSortChange,
}: TableProps<T>) {
  const [internalSortKey, setInternalSortKey] = useState<string | null>(null);
  const [internalSortDirection, setInternalSortDirection] = useState<'asc' | 'desc'>('asc');
  const [currentPage, setCurrentPage] = useState(1);

  const isControlledSort = typeof onSortChange === 'function';
  const sortKey = isControlledSort ? (controlledSortKey ?? null) : internalSortKey;
  const sortDirection = isControlledSort ? (controlledSortDirection ?? 'asc') : internalSortDirection;

  if (isLoading) {
    return <TableSkeleton rows={pageSize} columns={columns.length} />;
  }

  if (isError) {
    return <ErrorState onRetry={onRetry} />;
  }

  // Handle sorting (skip client-side sort when controlled server-side sorting is active)
  let sortedData = [...data];
  if (!isControlledSort && sortKey) {
    const activeCol = columns.find((col) => col.key === sortKey);
    sortedData.sort((a: any, b: any) => {
      if (activeCol?.sortFn) {
        const cmp = activeCol.sortFn(a, b);
        return sortDirection === 'asc' ? cmp : -cmp;
      }
      const valA = a[sortKey] ?? '';
      const valB = b[sortKey] ?? '';
      if (valA < valB) return sortDirection === 'asc' ? -1 : 1;
      if (valA > valB) return sortDirection === 'asc' ? 1 : -1;
      return 0;
    });
  }

  // Pagination calculations
  const totalPages = Math.max(1, Math.ceil(sortedData.length / pageSize));
  const startIndex = (currentPage - 1) * pageSize;
  const paginatedData = hidePagination ? sortedData : sortedData.slice(startIndex, startIndex + pageSize);

  const handleSort = (key: string) => {
    let nextKey: string | null = key;
    let nextDirection: 'asc' | 'desc' = 'asc';
    if (sortKey === key) {
      if (sortDirection === 'asc') {
        nextDirection = 'desc';
      } else {
        nextKey = null;
        nextDirection = 'asc';
      }
    }
    if (isControlledSort) {
      onSortChange?.(nextKey, nextDirection);
    } else {
      setInternalSortKey(nextKey);
      setInternalSortDirection(nextDirection);
    }
  };

  if (data.length === 0) {
    return <EmptyState title={emptyTitle} description={emptyDescription} />;
  }

  return (
    <div className="w-full bg-[var(--color-card)] border border-[var(--color-border)] rounded-xl shadow-md shadow-black/20 overflow-hidden">
      <div className="overflow-x-auto">
        <table className="w-full text-left border-collapse text-sm">
          <thead>
            <tr className="bg-white/50 border-b border-[var(--color-border)] text-xs font-semibold text-stone-600 uppercase tracking-wider">
              {columns.map((col) => (
                <th
                  key={col.key}
                  style={{ width: col.width }}
                  className={`px-4 py-3.5 select-none ${col.sortable ? 'cursor-pointer hover:text-stone-900 transition-colors' : ''} ${
                    col.align === 'center' ? 'text-center' : col.align === 'right' ? 'text-right' : 'text-left'
                  }`}
                  onClick={() => col.sortable && handleSort(col.key)}
                >
                  <div className={`flex items-center space-x-1 ${col.align === 'center' ? 'justify-center' : col.align === 'right' ? 'justify-end' : 'justify-start'}`}>
                    <span>{col.header}</span>
                    {col.sortable && (
                      <span className="text-stone-400">
                        {sortKey === col.key ? (
                          sortDirection === 'asc' ? (
                            <ArrowUp className="w-3.5 h-3.5 text-[var(--color-primary)]" />
                          ) : (
                            <ArrowDown className="w-3.5 h-3.5 text-[var(--color-primary)]" />
                          )
                        ) : (
                          <ArrowUpDown className="w-3 h-3 opacity-40 hover:opacity-100" />
                        )}
                      </span>
                    )}
                  </div>
                </th>
              ))}
            </tr>
          </thead>

          <tbody className="divide-y divide-[var(--color-border)]/60 text-stone-700">
            {paginatedData.map((item, idx) => {
              const customClass = rowClassName ? rowClassName(item) : '';
              return (
                <tr
                  key={item.id ?? idx}
                  onClick={() => onRowClick && onRowClick(item)}
                  className={`transition-colors duration-150 ${customClass || (onRowClick ? 'hover:bg-white/40' : 'hover:bg-white/20')} ${onRowClick ? 'cursor-pointer' : ''} ${customClass}`}
                >
                {columns.map((col) => (
                  <td
                    key={col.key}
                    className={`px-4 py-3.5 whitespace-nowrap ${
                      col.align === 'center' ? 'text-center' : col.align === 'right' ? 'text-right' : 'text-left'
                    }`}
                  >
                    {col.render ? col.render(item, idx) : (item as any)[col.key]}
                  </td>
                ))}
              </tr>
              );
            })}
          </tbody>
        </table>
      </div>

      {/* Enterprise Pagination Bar */}
      {!hidePagination && (
        <div className="flex flex-col sm:flex-row items-center justify-between gap-3 px-4 sm:px-5 py-3 border-t border-[var(--color-border)] bg-black/5 text-xs text-stone-500">
          <div className="text-center sm:text-left">
            Showing <span className="font-semibold text-stone-800">{startIndex + 1}</span> to{' '}
            <span className="font-semibold text-stone-800">
              {Math.min(startIndex + pageSize, sortedData.length)}
            </span>{' '}
            of <span className="font-semibold text-stone-800">{sortedData.length}</span> results
          </div>

          <div className="flex items-center space-x-2">
            <button
              onClick={() => setCurrentPage((p) => Math.max(1, p - 1))}
              disabled={currentPage === 1}
              className="p-1.5 rounded-lg border border-[var(--color-border)] bg-white hover:bg-[var(--color-card)] disabled:opacity-40 disabled:cursor-not-allowed transition-colors"
            >
              <ChevronLeft className="w-4 h-4" />
            </button>
            <span className="px-2 font-medium text-stone-700">
              Page {currentPage} of {totalPages}
            </span>
            <button
              onClick={() => setCurrentPage((p) => Math.min(totalPages, p + 1))}
              disabled={currentPage === totalPages}
              className="p-1.5 rounded-lg border border-[var(--color-border)] bg-white hover:bg-[var(--color-card)] disabled:opacity-40 disabled:cursor-not-allowed transition-colors"
            >
              <ChevronRight className="w-4 h-4" />
            </button>
          </div>
        </div>
      )}
    </div>
  );
}
