import React, { useCallback, useEffect, useMemo, useState } from 'react';
import { useSearchParams } from 'react-router-dom';
import { useQuery, useQueryClient } from '@tanstack/react-query';
import { Check, Plus, X } from 'lucide-react';
import { PageHeader } from '../components/layout/PageHeader';
import { Table } from '../components/common/Table';
import type { Column } from '../components/common/Table';
import { Button } from '../components/forms/Button';
import { Dropdown } from '../components/forms/Dropdown';
import { DatePicker } from '../components/forms/DatePicker';
import { TextInput } from '../components/forms/TextInput';
import { Modal } from '../components/forms/Modal';
import { useAuth } from '../context/AuthContext';
import { useCompany } from '../context/CompanyContext';
import { useSite } from '../context/SiteContext';
import { getEngineers } from '../services/engineers';
import {
  approveTransferRequest,
  cancelTransferRequest,
  createTransferRequest,
  getTransferRequests,
  rejectTransferRequest,
} from '../services/engineerSiteTransfers';
import type { EngineerSiteTransferRequest, TransferStatus } from '../services/engineerSiteTransfers';

const TRANSFER_ROLES = ['Main Admin', 'Global Admin', 'Manager', 'Company Admin', 'Fab Manager', 'Ops Executive'];
const APPROVER_ROLES = TRANSFER_ROLES;

const errorMessage = (error: any, fallback: string) => {
  const code = error?.status ?? error?.response?.status;
  if (code === 403) return 'You are not authorized for this transfer operation.';
  if (code === 404) return 'The transfer request could not be found.';
  if (code === 409) return error?.response?.data?.detail || 'The transfer is stale or conflicts with another request.';
  if (code === 400) return error?.response?.data?.detail || 'The transfer details are invalid.';
  return fallback;
};

export const EngineerTransferRequestsPage: React.FC = () => {
  const queryClient = useQueryClient();
  const { user } = useAuth();
  const { currentCompany } = useCompany();
  const { isVishay, sites } = useSite();
  const [searchParams] = useSearchParams();
  const [statusFilter, setStatusFilter] = useState<TransferStatus | ''>('PENDING');
  const [siteFilter, setSiteFilter] = useState('');
  const [requests, setRequests] = useState<EngineerSiteTransferRequest[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [formOpen, setFormOpen] = useState(false);
  const [review, setReview] = useState<{ request: EngineerSiteTransferRequest; action: 'approve' | 'reject' } | null>(null);
  const [remarks, setRemarks] = useState('');
  const [saving, setSaving] = useState(false);
  const [selectedEngineerId, setSelectedEngineerId] = useState(searchParams.get('engineer_id') || '');
  const [destinationSiteId, setDestinationSiteId] = useState('');
  const [effectiveDate, setEffectiveDate] = useState('');
  const companyId = currentCompany?.company_id || currentCompany?.id;
  const canUsePage = isVishay && TRANSFER_ROLES.includes(user?.role || '');
  const canApprove = APPROVER_ROLES.includes(user?.role || '');

  const engineersQuery = useQuery({
    queryKey: ['transfer-engineers', companyId],
    queryFn: () => getEngineers({ company_id: companyId, page: 1, pageSize: 1000 }),
    enabled: canUsePage && !!companyId && companyId !== 'all-data',
  });
  const engineers = engineersQuery.data?.data || [];
  const selectedEngineer = engineers.find((engineer) => engineer.id === selectedEngineerId);
  const destinationOptions = sites
    .filter((site) => site.site_id !== selectedEngineer?.primarySiteId)
    .map((site) => ({ value: site.site_id, label: `${site.site_code} · ${site.site_name}` }));

  const loadRequests = useCallback(async () => {
    setLoading(true);
    setError('');
    try {
      const result = await getTransferRequests({
        status: statusFilter || undefined,
        page: 1,
        page_size: 100,
      });
      setRequests(result.items || []);
    } catch (err) {
      setError(errorMessage(err, 'Unable to load transfer requests.'));
    } finally {
      setLoading(false);
    }
  }, [statusFilter]);

  useEffect(() => {
    if (canUsePage) void loadRequests();
    else setLoading(false);
  }, [canUsePage, loadRequests]);

  const filteredRequests = useMemo(
    () => siteFilter
      ? requests.filter((request) => request.source_site_id === siteFilter || request.destination_site_id === siteFilter)
      : requests,
    [requests, siteFilter],
  );

  const openCreate = () => {
    setSelectedEngineerId(searchParams.get('engineer_id') || '');
    setDestinationSiteId('');
    setEffectiveDate('');
    setError('');
    setFormOpen(true);
  };

  const submitCreate = async () => {
    if (!selectedEngineer || !destinationSiteId || !effectiveDate) {
      setError('Engineer, destination site, and effective date are required.');
      return;
    }
    setSaving(true);
    setError('');
    try {
      await createTransferRequest({ engineer_id: selectedEngineer.id, destination_site_id: destinationSiteId, requested_effective_date: effectiveDate });
      setFormOpen(false);
      await loadRequests();
    } catch (err) {
      setError(errorMessage(err, 'Unable to create the transfer request.'));
    } finally {
      setSaving(false);
    }
  };

  const submitReview = async () => {
    if (!review) return;
    setSaving(true);
    setError('');
    try {
      if (review.action === 'approve') await approveTransferRequest(review.request.transfer_request_id, remarks || undefined);
      else await rejectTransferRequest(review.request.transfer_request_id, remarks || undefined);
      await queryClient.invalidateQueries({ queryKey: ['engineers'] });
      await queryClient.invalidateQueries({ queryKey: ['engineer', review.request.engineer_id] });
      setReview(null);
      setRemarks('');
      await loadRequests();
    } catch (err) {
      setError(errorMessage(err, 'Unable to complete the transfer decision.'));
    } finally {
      setSaving(false);
    }
  };

  const cancel = async (request: EngineerSiteTransferRequest) => {
    if (!window.confirm(`Cancel the transfer request for ${request.engineer_name || 'this engineer'}?`)) return;
    setError('');
    try {
      await cancelTransferRequest(request.transfer_request_id);
      await loadRequests();
    } catch (err) {
      setError(errorMessage(err, 'Unable to cancel the transfer request.'));
    }
  };

  if (!canUsePage) return <div className="p-6 text-sm text-rose-600">Permanent transfer management is available only to authorized Vishay users.</div>;

  const columns: Column<EngineerSiteTransferRequest>[] = [
    { key: 'engineer_name', header: 'Engineer', sortable: true, render: (item) => <span className="font-semibold">{item.engineer_name || item.engineer_id}</span> },
    { key: 'source_site_code', header: 'From', render: (item) => item.source_site_code || item.source_site_id },
    { key: 'destination_site_code', header: 'To', render: (item) => item.destination_site_code || item.destination_site_id },
    { key: 'requested_effective_date', header: 'Effective', sortable: true },
    { key: 'requested_by_name', header: 'Requester', render: (item) => item.requested_by_name || item.requested_by },
    { key: 'requested_at', header: 'Requested', render: (item) => new Date(item.requested_at).toLocaleString() },
    { key: 'status', header: 'Status', render: (item) => <span className="font-semibold">{item.status}</span> },
    { key: 'actions', header: 'Actions', render: (item) => {
      const isRequester = item.requested_by === user?.id;
      const canReview = canApprove && !isRequester && item.status === 'PENDING';
      const canCancel = item.status === 'PENDING' && (isRequester || canApprove);
      return <div className="flex gap-1">{canReview && <><Button size="sm" variant="ghost" icon={<Check className="w-3.5 h-3.5" />} onClick={() => { setRemarks(''); setReview({ request: item, action: 'approve' }); }}>Approve</Button><Button size="sm" variant="ghost" icon={<X className="w-3.5 h-3.5" />} onClick={() => { setRemarks(''); setReview({ request: item, action: 'reject' }); }}>Reject</Button></>}{canCancel && <Button size="sm" variant="ghost" onClick={() => void cancel(item)}>Cancel</Button>}</div>;
    } },
  ];

  return <div className="p-4 sm:p-6">
    <PageHeader title="Permanent Site Transfers" subtitle="Request and review Vishay engineer primary-site changes." actions={<Button icon={<Plus className="w-4 h-4" />} onClick={openCreate}>Request transfer</Button>} />
    {error && <div className="mb-4 rounded-lg border border-rose-200 bg-rose-50 p-3 text-sm text-rose-700">{error}</div>}
    <div className="mb-4 grid gap-3 sm:grid-cols-2 max-w-xl">
      <Dropdown label="Status" value={statusFilter} onChange={(event) => setStatusFilter(event.target.value as TransferStatus | '')} options={[{ value: 'PENDING', label: 'Pending' }, { value: 'APPROVED', label: 'Approved' }, { value: 'REJECTED', label: 'Rejected' }, { value: 'CANCELLED', label: 'Cancelled' }, { value: '', label: 'All statuses' }]} />
      <Dropdown label="Site" value={siteFilter} onChange={(event) => setSiteFilter(event.target.value)} options={[{ value: '', label: 'All authorized sites' }, ...sites.map((site) => ({ value: site.site_id, label: `${site.site_code} · ${site.site_name}` }))]} />
    </div>
    <Table columns={columns} data={filteredRequests} isLoading={loading} onRetry={() => void loadRequests()} emptyTitle="No transfer requests" emptyDescription="No requests match the selected filters." />

    <Modal isOpen={formOpen} onClose={() => setFormOpen(false)} title="Request permanent transfer" subtitle="Primary site changes only take effect after approval.">
      <div className="space-y-4">
        <Dropdown label="Engineer" value={selectedEngineerId} onChange={(event) => { setSelectedEngineerId(event.target.value); setDestinationSiteId(''); }} options={[{ value: '', label: 'Select an engineer' }, ...engineers.filter((engineer) => !!engineer.primarySiteId).map((engineer) => ({ value: engineer.id, label: `${engineer.name} · ${engineer.customerId || engineer.orbitId}` }))]} />
        <div className="rounded-lg border border-slate-200 bg-slate-50 p-3 text-sm"><div className="text-xs font-semibold uppercase text-slate-500">Current primary site</div><div className="mt-1 font-semibold">{sites.find((site) => site.site_id === selectedEngineer?.primarySiteId)?.site_code || 'Unassigned'}</div></div>
        <Dropdown label="Destination site" value={destinationSiteId} onChange={(event) => setDestinationSiteId(event.target.value)} options={[{ value: '', label: 'Select an authorized destination' }, ...destinationOptions]} disabled={!selectedEngineer} />
        <DatePicker label="Requested effective date" value={effectiveDate} onChange={(event) => setEffectiveDate(event.target.value)} />
        <div className="flex justify-end gap-2"><Button variant="outline" onClick={() => setFormOpen(false)}>Cancel</Button><Button loading={saving} onClick={() => void submitCreate()}>Submit request</Button></div>
      </div>
    </Modal>

    <Modal isOpen={!!review} onClose={() => setReview(null)} title={review?.action === 'approve' ? 'Approve transfer' : 'Reject transfer'} subtitle="Confirm the decision and optionally record remarks.">
      <div className="space-y-4"><TextInput label="Decision remarks" value={remarks} onChange={(event) => setRemarks(event.target.value)} /><div className="flex justify-end gap-2"><Button variant="outline" onClick={() => setReview(null)}>Cancel</Button><Button loading={saving} variant={review?.action === 'approve' ? 'primary' : 'danger'} onClick={() => void submitReview()}>{review?.action === 'approve' ? 'Confirm approval' : 'Confirm rejection'}</Button></div></div>
    </Modal>
  </div>;
};

export default EngineerTransferRequestsPage;
