import React, { useCallback, useEffect, useState } from 'react';
import { Check, Edit2, Plus, UserX } from 'lucide-react';
import { PageHeader } from '../components/layout/PageHeader';
import { Button } from '../components/forms/Button';
import { Dropdown } from '../components/forms/Dropdown';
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
  const [selectedUser, setSelectedUser] = useState('');
  const [selectedAccessLevel, setSelectedAccessLevel] = useState<'READ' | 'WRITE'>('READ');
  const [active, setActive] = useState(true);
  const [saving, setSaving] = useState(false);

  const load = useCallback(async () => {
    setLoading(true);
    setError('');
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
    setSelectedUser('');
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
    try {
      if (editing) {
        await updateSiteAccess(editing.access_id, { access_level: selectedAccessLevel, is_active: active });
      } else {
        if (!selectedUser || !selectedSite) return;
        await grantSiteAccess({ user_id: selectedUser, site_id: selectedSite, access_level: selectedAccessLevel, is_active: active });
      }
      setModalOpen(false);
      await load();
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
    if (!window.confirm(`Revoke site access for ${item.user_name}?`)) return;
    try {
      await revokeSiteAccess(item.access_id);
      await load();
    } catch (err: any) {
      const status = responseStatus(err);
      setError(status === 403
        ? 'You are not authorized to revoke this assignment.'
        : status === 404
          ? 'The site access endpoint is unavailable on the current backend deployment.'
          : 'Unable to revoke site access.');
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
    { key: 'actions', header: 'Actions', render: (item) => <div className="flex gap-1"><Button size="sm" variant="ghost" icon={<Edit2 className="w-3.5 h-3.5" />} onClick={() => openEdit(item)}>Edit</Button>{item.is_active && <Button size="sm" variant="ghost" icon={<UserX className="w-3.5 h-3.5" />} onClick={() => void revoke(item)}>Revoke</Button>}</div> },
  ];

  return (
    <div className="p-4 sm:p-6">
      <PageHeader title="Vishay Site Access" subtitle="Manage authorized users for Vishay sites." actions={<Button icon={<Plus className="w-4 h-4" />} onClick={openNew}>Grant access</Button>} />
      {error && <div className="mb-4 rounded-lg border border-rose-200 bg-rose-50 p-3 text-sm text-rose-700">{error}</div>}
      <div className="mb-4 max-w-xs"><Dropdown label="Filter site" value={selectedSite} onChange={(e) => setSelectedSite(e.target.value)} options={[{ value: '', label: 'All authorized sites' }, ...sites.map((site) => ({ value: site.site_id, label: `${site.site_code} · ${site.site_name}` }))]} /></div>
      <Table columns={columns} data={assignments} isLoading={loading} emptyTitle="No site access assignments" emptyDescription="No assignments match the selected site." onRetry={() => void load()} />

      <Modal isOpen={modalOpen} onClose={() => setModalOpen(false)} title={editing ? 'Edit site access' : 'Grant site access'} subtitle="Authorization is enforced by the backend.">
        <div className="space-y-4">
          {!editing && <Dropdown label="User" value={selectedUser} onChange={(e) => setSelectedUser(e.target.value)} options={[{ value: '', label: 'Select a Vishay user' }, ...eligibleUsers.map((candidate) => ({ value: candidate.user_id, label: `${candidate.full_name} · ${candidate.email}` }))]} />}
          {!editing && <Dropdown label="Site" value={selectedSite} onChange={(e) => setSelectedSite(e.target.value)} options={[{ value: '', label: 'Select a site' }, ...sites.map((site) => ({ value: site.site_id, label: `${site.site_code} · ${site.site_name}` }))]} />}
          <Dropdown label="Access level" value={selectedAccessLevel} onChange={(e) => setSelectedAccessLevel(e.target.value as 'READ' | 'WRITE')} options={['READ', 'WRITE']} />
          <Dropdown label="Status" value={active ? 'active' : 'inactive'} onChange={(e) => setActive(e.target.value === 'active')} options={[{ value: 'active', label: 'Active' }, { value: 'inactive', label: 'Inactive' }]} />
          <div className="flex justify-end gap-2"><Button variant="outline" onClick={() => setModalOpen(false)}>Cancel</Button><Button loading={saving} icon={<Check className="w-4 h-4" />} onClick={() => void save()} disabled={!editing && (!selectedUser || !selectedSite)}>Save</Button></div>
        </div>
      </Modal>
    </div>
  );
};

export default SiteAccessPage;
