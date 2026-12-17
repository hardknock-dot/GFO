import React, { useState } from 'react';
import { useSkills } from '../hooks/useSkills';
import { PageHeader } from '../components/layout/PageHeader';
import { Table } from '../components/common/Table';
import type { Column } from '../components/common/Table';
import { GlobalSearch } from '../components/common/GlobalSearch';
import { Dropdown } from '../components/forms/Dropdown';
import { Button } from '../components/forms/Button';
import type { Skill } from '../types';
import { Plus } from 'lucide-react';

import { useAuth } from '../context/AuthContext';
import { useCompany } from '../context/CompanyContext';
import { useSite } from '../context/SiteContext';

export const SkillsPage: React.FC = () => {
  const { canEdit } = useAuth();
  const { currentCompany } = useCompany();
  const { isVishay } = useSite();
  const [search, setSearch] = useState('');
  const [categoryFilter, setCategoryFilter] = useState('All');

  const companyId = currentCompany?.company_id || currentCompany?.id;
  const { data: res, isLoading, isError, refetch } = useSkills({ search, category: categoryFilter, company_id: companyId });
  const skills = res?.data || [];

  const columns: Column<Skill>[] = isVishay ? [
    { key: 'equipmentManufacturer', header: 'Equipment Manufacturer', sortable: true },
    { key: 'waferSize', header: 'Wafer Size', sortable: true },
    { key: 'model', header: 'Model', sortable: true },
    { key: 'process', header: 'Process', sortable: true },
    { key: 'chamber', header: 'Chamber', sortable: true },
    { key: 'yearsExperience', header: 'Years Experience', sortable: true },
    { key: 'lastTimeOnTool', header: 'Last Time on Tool', sortable: true },
    { key: 'skillLevel', header: 'Skill Level', sortable: true },
    { key: 'preventiveMaintenance', header: 'PM', render: (s) => s.preventiveMaintenance ? 'Yes' : 'No' },
    { key: 'correctiveMaintenance', header: 'CM', render: (s) => s.correctiveMaintenance ? 'Yes' : 'No' },
    { key: 'processStartup', header: 'Process Startup', render: (s) => s.processStartup ? 'Yes' : 'No' },
    { key: 'installationExperience', header: 'Installation', render: (s) => s.installationExperience ? 'Yes' : 'No' },
    { key: 'decommissionExperience', header: 'Decommission', render: (s) => s.decommissionExperience ? 'Yes' : 'No' },
    { key: 'vendorTrained', header: 'Vendor Trained', render: (s) => s.vendorTrained ? 'Yes' : 'No' },
    { key: 'mostRelevantPosition', header: 'Most Relevant Position', sortable: true },
    { key: 'certificationLevel', header: 'Certification Level', sortable: true },
  ] : [
    { key: 'country', header: 'Country', sortable: true },
    { key: 'fab', header: 'Fab', sortable: true },
    { key: 'waferSize', header: 'Wafer Size', sortable: true },
    { key: 'toolType', header: 'Tool Type', sortable: true },
    { key: 'startDate', header: 'Start Date', sortable: true },
    { key: 'endDate', header: 'End Date', sortable: true },
    { key: 'numberOfTools', header: 'Number of Tools', sortable: true },
    { key: 'role', header: 'Role', sortable: true },
    { key: 'previousProcessStartup', header: 'Previous Process Startup', render: (s) => s.previousProcessStartup ? 'Yes' : 'No' },
    { key: 'previousCmPm', header: 'Previous CM/PM', render: (s) => s.previousCmPm ? 'Yes' : 'No' },
    { key: 'readyForPrimaryRole', header: 'Ready for Primary Role', render: (s) => s.readyForPrimaryRole ? 'Yes' : 'No' },
    { key: 'comments', header: 'Comments', sortable: true },
  ];

  return (
    <div className="space-y-6">
      <PageHeader
        title="Semiconductor Tool Skills Matrix"
        subtitle={isVishay ? 'Vishay equipment competency matrix.' : 'LAM and CCS equipment skill matrix.'}
        actions={canEdit ? <Button icon={<Plus className="w-4 h-4" />} onClick={() => alert('FastAPI Skill Certification Endpoint')}>Log Skill Assessment</Button> : undefined}
      />

      <div className="p-4 bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 rounded-xl shadow-sm flex flex-col md:flex-row md:items-center justify-between gap-4">
        <GlobalSearch onSearch={(q) => setSearch(q)} placeholder="Search by tool chamber model, category, or competency level..." />
        {!isVishay && <div className="w-full sm:w-48">
          <Dropdown value={categoryFilter} onChange={(e) => setCategoryFilter(e.target.value)} options={['All', 'Etch', 'Deposition', 'Clean', 'Metrology', 'Ion Implantation']} />
        </div>}
      </div>

      <Table columns={columns} data={skills} isLoading={isLoading} isError={isError} onRetry={refetch} emptyTitle="No Skills Competencies Found" />
    </div>
  );
};
