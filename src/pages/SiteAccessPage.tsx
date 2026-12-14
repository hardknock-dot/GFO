import React, { useCallback, useEffect, useState } from 'react';
import { Check, Edit2, Plus, Trash2 } from 'lucide-react';
import { PageHeader } from '../components/layout/PageHeader';
import { Button } from '../components/forms/Button';
import { Dropdown } from '../components/forms/Dropdown';
import { SearchableMultiSelect } from '../components/forms/SearchableMultiSelect';
import { Modal } from '../components/forms/Modal';
import { Table } from '../components/common/Table';
import type { Column } from '../components/common/Table';
import { useAuth } from '../context/AuthContext';
import { useSite } from '../context/SiteContext';
import {
  getEligibleSiteAccessUsers,
  getSiteAccess,
  grantSiteAccess,
  revokeSiteAccess,
  updateSiteAccess,
} from '../services/sites';
import type { EligibleSiteAccessUser, SiteAccessAssignment } from '../services/sites';

const ADMIN_ROLES = ['Main Admin', 'Global Admin', 'Manager', 'Company Admin'];

const responseStatus = (error: any): number | undefined => error?.status ?? error?.response?.status;

export const SiteAccessPage: React.FC = () => {
  const { user } = useAuth();
  const { sites } = useSite();
  const [assignments, setAssignments] = useState<SiteAccessAssignment[]>([]);
  const [eligibleUsers, setEligibleUsers] = useState<EligibleSiteAccessUser[]>([]);
  const [selectedSite, setSelectedSite] = useState('');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [modalOpen, setModalOpen] = useState(false);
  const [editing, setEditing] = useState<SiteAccessAssignment | null>(null);
  const [selectedUsers, setSelectedUsers] = useState<string[]>([]);
  const [selectedSites, setSelectedSites] = useState<string[]>([]);
  const [selectedAccessLevel, setSelectedAccessLevel] = useState<'READ' | 'WRITE'>('READ');
  const [active, setActive] = useState(true);
  const [saving, setSaving] = useState(false);
  const [deletingId, setDeletingId] = useState<string | null>(null);
  const [successMessage, setSuccessMessage] = useState('');

  const selectedEligibleUsers = eligibleUsers.filter((candidate) => selectedUsers.includes(candidate.user_id));
  const canGrantWrite = selectedEligibleUsers.length === 0 || selectedEligibleUsers.every(
    (candidate) => !['Client', 'Viewer'].includes(candidate.role),
  );

  useEffect(() => {
    if (!canGrantWrite && selectedAccessLevel === 'WRITE') setSelectedAccessLevel('READ');
  }, [canGrantWrite, selectedAccessLevel]);

  const load = useCallback(async () => {
    setLoading(true);
    setError('');
    setSuccessMessage('');
    try {
      const [access, users] = await Promise.all([
        getSiteAccess(selectedSite ? { site_id: selectedSite } : undefined),
        getEligibleSiteAccessUsers(),
      ]);
      setAssignments(access.items || []);
      setEligibleUsers(users);
    } catch (err: any) {
      const status = responseStatus(err);
      setError(status === 403
        ? 'You are not authorized to manage Vishay site access.'
        : status === 404
          ? 'The site access endpoint is unavailable on the current backend deployment.'
          : 'Unable to load site access data.');
    } finally {
      setLoading(false);
    }
  }, [selectedSite]);

  useEffect(() => {
    if (ADMIN_ROLES.includes(user?.role || '')) void load();
    else setLoading(false);
  }, [load, user?.role]);

  const openNew = () => {
    setEditing(null);
    setSelectedUsers([]);
    setSelectedSites([]);
    setSelectedAccessLevel('READ');
    setActive(true);
    setModalOpen(true);
  };

  const openEdit = (item: SiteAccessAssignment) => {
    setEditing(item);
    setSelectedAccessLevel(item.access_level);
    setActive(item.is_active);
    setModalOpen(true);
  };

  const save = async () => {
    setSaving(true);
    setError('');
    setSuccessMessage('');
    let batchError = '';
    let batchSuccess = '';
    try {
      if (editing) {
        await updateSiteAccess(editing.access_id, { access_level: selectedAccessLevel, is_active: active });
      } else {
        if (selectedUsers.length === 0 || selectedSites.length === 0) return;
        const assignments = selectedUsers.flatMap((userId) => selectedSites.map((siteId) => ({ userId, siteId })));
        const results = await Promise.allSettled(assignments.map(({ userId, siteId }) => grantSiteAccess({
          user_id: userId,
          site_id: siteId,
          access_level: selectedAccessLevel,
          is_active: active,
        })));
        const succeeded = results.filter((result) => result.status === 'fulfilled').length;
        const failures = results
          .map((result, index) => ({ result, assignment: assignments[index] }))
          .filter(({ result }) => result.status === 'rejected');
        const failureText = failures.map(({ result, assignment }) => {
          const candidate = eligibleUsers.find((item) => item.user_id === assignment.userId);
          const site = sites.find((item) => item.site_id === assignment.siteId);
          const reason = (result as PromiseRejectedResult).reason;
          const detail = reason?.details?.detail || reason?.message || 'request rejected';
          return `${candidate?.full_name || 'Selected user'} / ${site?.site_code || 'selected site'}: ${detail}`;
        });
        if (failures.length > 0) {
          batchError = `${succeeded} assignment(s) succeeded; ${failures.length} failed. ${failureText.join(' ')}`;
        } else {
          batchSuccess = `${succeeded} site access assignment(s) granted successfully.`;
        }
      }
      setModalOpen(false);
      setSelectedUsers([]);
      setSelectedSites([]);
      await load();
      if (batchError) setError(batchError);
      if (batchSuccess) setSuccessMessage(batchSuccess);
    } catch (err: any) {
      const status = responseStatus(err);
      setError(status === 403
        ? 'You are not authorized to change this site access assignment.'
        : status === 404
          ? 'The site access endpoint is unavailable on the current backend deployment.'
          : 'Unable to save the site access assignment.');
    } finally {
      setSaving(false);
    }
  };

  const revoke = async (item: SiteAccessAssignment) => {
    if (!window.confirm(`Delete site access for ${item.user_name} at ${item.site_code}? This will deactivate the assignment.`)) return;
    setDeletingId(item.access_id);
    setError('');
    setSuccessMessage('');
    try {
      await revokeSiteAccess(item.access_id);
      await load();
      setSuccessMessage(`Site access deleted for ${item.user_name} at ${item.site_code}.`);
    } catch (err: any) {
      const status = responseStatus(err);
      setError(status === 403
        ? 'You are not authorized to revoke this assignment.'
        : status === 404
          ? 'The site access endpoint is unavailable on the current backend deployment.'
          : 'Unable to delete site access.');
    } finally {
      setDeletingId(null);
    }
  };

  if (!ADMIN_ROLES.includes(user?.role || '')) {
    return <div className="p-6 text-sm text-rose-600">You are not authorized to manage site access.</div>;
  }

  const columns: Column<SiteAccessAssignment>[] = [
    { key: 'user_name', header: 'User', sortable: true, render: (item) => <div><div className="font-semibold">{item.user_name}</div><div className="text-xs text-stone-500">{item.user_email}</div></div> },
    { key: 'site_code', header: 'Site', render: (item) => `${item.site_code} · ${item.site_name}` },
    { key: 'access_level', header: 'Access', render: (item) => <span className="font-semibold">{item.access_level}</span> },
    { key: 'is_active', header: 'Status', render: (item) => <span className={item.is_active ? 'text-emerald-600' : 'text-stone-500'}>{item.is_active ? 'Active' : 'Inactive'}</span> },
    { key: 'updated_at', header: 'Updated', render: (item) => new Date(item.updated_at).toLocaleString() },
    { key: 'actions', header: 'Actions', render: (item) => <div className="flex gap-1"><Button size="sm" variant="ghost" icon={<Edit2 className="w-3.5 h-3.5" />} onClick={() => openEdit(item)}>Edit</Button><Button size="sm" variant="ghost" loading={deletingId === item.access_id} icon={<Trash2 className="w-3.5 h-3.5 text-rose-600" />} onClick={() => void revoke(item)}>Delete</Button></div> },
  ];

  return (
    <div className="p-4 sm:p-6">
      <PageHeader title="Vishay Site Access" subtitle="Manage authorized users for Vishay sites." actions={<Button icon={<Plus className="w-4 h-4" />} onClick={openNew}>Grant access</Button>} />
      {error && <div className="mb-4 rounded-lg border border-rose-200 bg-rose-50 p-3 text-sm text-rose-700">{error}</div>}
      {successMessage && <div className="mb-4 rounded-lg border border-emerald-200 bg-emerald-50 p-3 text-sm text-emerald-700">{successMessage}</div>}
      <div className="mb-4 max-w-xs"><Dropdown label="Filter site" value={selectedSite} onChange={(e) => setSelectedSite(e.target.value)} options={[{ value: '', label: 'All authorized sites' }, ...sites.map((site) => ({ value: site.site_id, label: `${site.site_code} · ${site.site_name}` }))]} /></div>
      <Table columns={columns} data={assignments} isLoading={loading} emptyTitle="No site access assignments" emptyDescription="No assignments match the selected site." onRetry={() => void load()} />

      <Modal isOpen={modalOpen} onClose={() => setModalOpen(false)} title={editing ? 'Edit site access' : 'Grant site access'} subtitle="Authorization is enforced by the backend.">
        <div className="space-y-4">
          {!editing && <SearchableMultiSelect
            label="Users"
            options={eligibleUsers.map((candidate) => ({
              value: candidate.user_id,
              label: `${candidate.full_name} · ${candidate.email} · ${candidate.role}`,
            }))}
            selectedValues={selectedUsers}
            onChange={setSelectedUsers}
            placeholder="Search eligible Vishay users..."
          />}
          {!editing && <SearchableMultiSelect
            label="Sites"
            options={sites.map((site) => ({ value: site.site_id, label: `${site.site_code} · ${site.site_name}` }))}
            selectedValues={selectedSites}
            onChange={setSelectedSites}
            placeholder="Search authorized sites..."
          />}
          <Dropdown label="Access level" value={selectedAccessLevel} onChange={(e) => setSelectedAccessLevel(e.target.value as 'READ' | 'WRITE')} options={canGrantWrite ? ['READ', 'WRITE'] : ['READ']} />
          <Dropdown label="Status" value={active ? 'active' : 'inactive'} onChange={(e) => setActive(e.target.value === 'active')} options={[{ value: 'active', label: 'Active' }, { value: 'inactive', label: 'Inactive' }]} />
          <div className="rounded-lg bg-slate-50 p-3 text-xs text-slate-600">{editing ? 'Update the selected assignment.' : `${selectedUsers.length} user(s) × ${selectedSites.length} site(s) = ${selectedUsers.length * selectedSites.length} assignment(s)`}</div>
          <div className="flex justify-end gap-2"><Button variant="outline" onClick={() => setModalOpen(false)}>Cancel</Button><Button loading={saving} icon={<Check className="w-4 h-4" />} onClick={() => void save()} disabled={!editing && (selectedUsers.length === 0 || selectedSites.length === 0)}>Grant access</Button></div>
        </div>
      </Modal>
    </div>
  );
};

export default SiteAccessPage;
