import React, { useMemo, useState } from 'react';
import { AlertTriangle, CalendarClock, CheckCircle2, User } from 'lucide-react';
import { PageHeader } from '../components/layout/PageHeader';
import { Table } from '../components/common/Table';
import type { Column } from '../components/common/Table';
import { Dropdown } from '../components/forms/Dropdown';
import { usePto } from '../hooks/usePto';
import { useSite } from '../context/SiteContext';
import type { PTORecord } from '../services/pto';

const formatDate = (value?: string | null) => value ? new Date(`${value}T00:00:00`).toLocaleDateString() : '—';

export const PtoPage: React.FC = () => {
  const { isVishay, sites } = useSite();
  const [siteId, setSiteId] = useState('');
  const { data = [], isLoading, isError, refetch } = usePto(siteId || undefined);
  const active = useMemo(() => data.filter((item) => item.status === 'ACTIVE'), [data]);
  const completed = useMemo(() => data.filter((item) => item.status === 'COMPLETED'), [data]);

  const columns: Column<PTORecord>[] = [
    { key: 'engineer_name', header: 'Engineer', sortable: true, render: (item) => <span className="flex items-center gap-2 font-semibold"><User className="h-3.5 w-3.5 text-slate-400" />{item.engineer_name}</span> },
    { key: 'employee_id', header: 'Engineer ID', render: (item) => item.employee_id || '—' },
    { key: 'site_code', header: 'Fab', render: (item) => item.site_code ? `${item.site_code}${item.site_name ? ` — ${item.site_name}` : ''}` : '—' },
    { key: 'deployment_end_date', header: 'Deployment End', render: (item) => formatDate(item.deployment_end_date) },
    { key: 'pto_start_date', header: 'PTO Start', render: (item) => formatDate(item.pto_start_date) },
    { key: 'pto_completion_date', header: 'PTO Completion', render: (item) => formatDate(item.pto_completion_date) },
    { key: 'remaining_days', header: 'Remaining Days', render: (item) => item.status === 'ACTIVE' ? item.remaining_days : '—' },
  ];

  return (
    <div className="space-y-6">
      <PageHeader title="Post-Deployment PTO" subtitle="Derived one-calendar-month recovery periods after completed deployments." />
      {isVishay && (
        <Dropdown
          label="Fab"
          value={siteId}
          onChange={(event) => setSiteId(event.target.value)}
          options={[{ value: '', label: 'All authorized fabs' }, ...sites.map((site) => ({ value: site.site_id, label: `${site.site_code} — ${site.site_name}` }))]}
        />
      )}
      {isError ? (
        <div className="rounded-xl border border-rose-200 bg-rose-50 p-4 text-sm text-rose-700">PTO records could not be loaded. <button className="underline" onClick={() => refetch()}>Retry</button></div>
      ) : isLoading ? (
        <div className="rounded-xl border border-slate-200 p-6 text-sm text-slate-500">Loading PTO records…</div>
      ) : (
        <>
          <section className="space-y-3">
            <h2 className="flex items-center gap-2 text-sm font-bold"><CalendarClock className="h-4 w-4" /> Active PTO</h2>
            {active.length === 0 ? <div className="rounded-xl border border-slate-200 p-6 text-sm text-slate-500">No active post-deployment PTO periods.</div> : <Table columns={columns} data={active} />}
          </section>
          <section className="space-y-3">
            <h2 className="flex items-center gap-2 text-sm font-bold"><CheckCircle2 className="h-4 w-4 text-emerald-600" /> Completed PTO History</h2>
            {completed.map((item) => item.alert && <div key={`${item.pto_id}-alert`} className="flex items-center gap-2 rounded-lg border border-amber-200 bg-amber-50 p-3 text-xs text-amber-800"><AlertTriangle className="h-4 w-4" />{item.alert}</div>)}
            {completed.length === 0 ? <div className="rounded-xl border border-slate-200 p-6 text-sm text-slate-500">No completed PTO history.</div> : <Table columns={columns} data={completed} />}
          </section>
        </>
      )}
    </div>
  );
};

export default PtoPage;
