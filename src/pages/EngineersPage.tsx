import React, { useState, useMemo, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import {
  useEngineers,
  useCreateEngineer,
  useUpdateEngineer,
  useDeleteEngineer,
} from '../hooks/useEngineers';
import {
  getEngineerFilterOptions,
  type EngineerFilterOptions,
} from '../services/engineers';
import {
  useEngineerDeletionRequests,
  useRequestEngineerDeletion,
  useApproveEngineerDeletionRequest,
  useRejectEngineerDeletionRequest,
} from '../hooks/useEngineerDeletionRequests';
import type { Engineer } from '../types';
import { PageHeader } from '../components/layout/PageHeader';
import { Table } from '../components/common/Table';
import type { Column } from '../components/common/Table';
import { SearchableMultiSelect } from '../components/forms/SearchableMultiSelect';
import { Dropdown } from '../components/forms/Dropdown';
import { Button } from '../components/forms/Button';
import { TextInput } from '../components/forms/TextInput';
import { DatePicker } from '../components/forms/DatePicker';
import { Modal } from '../components/forms/Modal';
import { useCompany } from '../context/CompanyContext';
import { useAuth } from '../context/AuthContext';
import { useSite } from '../context/SiteContext';
import { FindEngineerMatchDrawer } from '../components/engineers/FindEngineerMatchDrawer';
import {
  UserPlus,
  UserCheck,
  User,
  MapPin,
  Wrench,
  Edit,
  Trash2,
  Building2,
  ShieldAlert,
  Check,
  X,
  Search,
  SlidersHorizontal,
  ChevronDown,
  RotateCcw,
} from 'lucide-react';

const VISHAY_MODULE_OPTIONS = [
  'Dry Etch',
  'Wet Etch',
  'Photolithography',
  'Thin Film',
  'CMP',
  'Diffusion',
  'Metrology',
  'Implant',
];
const MODULE_TYPE_OPTIONS = [
  { value: '', label: 'None' },
  { value: 'Equipment', label: 'Equipment' },
  { value: 'Process', label: 'Process' },

];
const COMPETENCY_LEVEL_OPTIONS = [
  { value: 'NONE', label: 'None' },
  { value: 'PM_TECH', label: 'PM Tech' },
  { value: 'SENIOR_ENGINEER', label: 'Senior Engineer' },
];

export const EngineersPage: React.FC = () => {
  const navigate = useNavigate();
  const { currentCompany } = useCompany();
  const { user, canEdit } = useAuth();
  const { isVishay, sites } = useSite();
  const isGlobalAdmin = user?.role === 'Main Admin' || user?.role === 'Global Admin';
  const isManager = user?.role === 'Manager' || user?.role === 'Company Admin';
  const canApproveDeletion = isGlobalAdmin || isManager;

  const createEngineerMutation = useCreateEngineer();
  const updateEngineerMutation = useUpdateEngineer();
  const deleteEngineerMutation = useDeleteEngineer();

  const companyId = currentCompany.id === 'all-data' ? undefined : (currentCompany.company_id || currentCompany.id);
  const { data: deletionRequests = [] } = useEngineerDeletionRequests(companyId);
  const requestDeletionMutation = useRequestEngineerDeletion();
  const approveDeletionMutation = useApproveEngineerDeletionRequest();
  const rejectDeletionMutation = useRejectEngineerDeletionRequest();

  // Dynamic filter options metadata state
  const [filterOptions, setFilterOptions] = useState<EngineerFilterOptions>({
    tool_modules: [],
    tool_names: [],
    countries: [],
    fabs: [],
    consumer_experience: { min: 0, max: 20 },
    industry_experience: { min: 0, max: 20 },
  });

  // Search & Filter state
  const [search, setSearch] = useState('');
  const [statusFilter, setStatusFilter] = useState('All');
  const [countryFilter, setCountryFilter] = useState('All');
  const [customerMin, setCustomerMin] = useState<number | null>(null);
  const [customerMax, setCustomerMax] = useState<number | null>(null);
  const [industryMin, setIndustryMin] = useState<number | null>(null);
  const [industryMax, setIndustryMax] = useState<number | null>(null);
  const [toolModules, setToolModules] = useState<string[]>([]);
  const [toolNames, setToolNames] = useState<string[]>([]);
  const [fabs, setFabs] = useState<string[]>([]);
  const [isFilterPanelOpen, setIsFilterPanelOpen] = useState(false);

  // Pagination state
  const [page, setPage] = useState(1);
  const [pageSize, setPageSize] = useState(20);
  const [sortKey, setSortKey] = useState<string | null>(null);
  const [sortDirection, setSortDirection] = useState<'asc' | 'desc'>('asc');

  // Modals state
  const [isAddEditModalOpen, setIsAddEditModalOpen] = useState(false);
  const [isDeleteModalOpen, setIsDeleteModalOpen] = useState(false);
  const [isMatchDrawerOpen, setIsMatchDrawerOpen] = useState(false);
  const [siteFilter, setSiteFilter] = useState('');
  const [selectedEngineer, setSelectedEngineer] = useState<Engineer | null>(null);
  const [deleteReason, setDeleteReason] = useState('');

  // Form state
  const [formData, setFormData] = useState({
    name: '',
    goesBy: '',
    customerId: '',
    orbitId: '',
    level: 'NONE',
    joinDate: '',
    primaryTool: isVishay ? '' : 'Etch',
    moduleType: '',
    customerExperience: '',
    yearsExperience: '',
    status: 'Active',
    statusReason: '',
    email: '',
    phoneNumber: '',
    primarySiteId: '',
  });

  const [formErrors, setFormErrors] = useState<Record<string, string>>({});
  const [apiError, setApiError] = useState<string | null>(null);
  const [successMessage, setSuccessMessage] = useState<string | null>(null);

  // Load filter options metadata when company changes
  useEffect(() => {
    let isMounted = true;
    getEngineerFilterOptions(companyId)
      .then((res) => {
        if (isMounted && res) {
          const custExp = res.customer_experience || res.consumer_experience || { min: 0, max: 20 };
          setFilterOptions({
            tool_modules: res.tool_modules || [],
            tool_names: res.tool_names || [],
            countries: res.countries || [],
            fabs: res.fabs || [],
            consumer_experience: custExp,
            customer_experience: custExp,
            industry_experience: res.industry_experience || { min: 0, max: 20 },
          });
        }
      })
      .catch((err) => {
        console.error('Failed to load engineer filter options:', err);
      });
    return () => {
      isMounted = false;
    };
  }, [companyId]);

  // Range Slider bounds with fallback
  const expBounds = useMemo(() => {
    const custOpt = filterOptions?.customer_experience || filterOptions?.consumer_experience;
    const indOpt = filterOptions?.industry_experience;
    return {
      customerMin: custOpt?.min ?? 0,
      customerMax: Math.max(custOpt?.max ?? 20, 1),
      industryMin: 0,
      industryMax: Math.max(indOpt?.max ?? 20, 1),
    };
  }, [filterOptions]);

  const currentCustomerMin = customerMin !== null ? customerMin : expBounds.customerMin;
  const currentCustomerMax = customerMax !== null ? customerMax : expBounds.customerMax;
  const currentIndustryMin = industryMin !== null ? industryMin : expBounds.industryMin;
  const currentIndustryMax = industryMax !== null ? industryMax : expBounds.industryMax;

  // Active filters count
  const activeFiltersCount =
    (search.trim() ? 1 : 0) +
    (statusFilter !== 'All' ? 1 : 0) +
    (countryFilter !== 'All' && countryFilter !== '' ? 1 : 0) +
    (customerMin !== null || customerMax !== null ? 1 : 0) +
    (industryMin !== null || industryMax !== null ? 1 : 0) +
    (toolModules.length > 0 ? 1 : 0) +
    (toolNames.length > 0 ? 1 : 0) +
    (fabs.length > 0 ? 1 : 0) +
    (siteFilter ? 1 : 0);

  // Clear all filters action
  const handleClearFilters = () => {
    setSearch('');
    setStatusFilter('All');
    setCountryFilter('All');
    setCustomerMin(null);
    setCustomerMax(null);
    setIndustryMin(null);
    setIndustryMax(null);
    setToolModules([]);
    setToolNames([]);
    setFabs([]);
    setSiteFilter('');
    setPage(1);
  };

  // React Query fetch for server-side paginated engineers
  const { data: res, isLoading, isError, refetch } = useEngineers({
    search: search.trim() || undefined,
    q: search.trim() || undefined,
    status: statusFilter !== 'All' ? statusFilter : undefined,
    country: countryFilter !== 'All' && countryFilter !== '' ? countryFilter : undefined,
    consumer_min: customerMin !== null ? customerMin : undefined,
    consumer_max: customerMax !== null ? customerMax : undefined,
    customer_min: customerMin !== null ? customerMin : undefined,
    customer_max: customerMax !== null ? customerMax : undefined,
    industry_min: industryMin !== null ? industryMin : undefined,
    industry_max: industryMax !== null ? industryMax : undefined,
    tool_modules: toolModules.length > 0 ? toolModules : undefined,
    tool_names: toolNames.length > 0 ? toolNames : undefined,
    fabs: fabs.length > 0 ? fabs : undefined,
    primary_site_id: isVishay && siteFilter !== 'unassigned' ? (siteFilter || undefined) : undefined,
    primary_site_unassigned: isVishay && siteFilter === 'unassigned',
    page,
    limit: pageSize,
    pageSize,
    sort_by: sortKey || undefined,
    sort_order: sortKey ? sortDirection : undefined,
  });

  // Display engineers directly from server response to maintain precise database-level filtering and pagination
  const filteredEngineers = res?.data || [];

  // Derived available countries list from metadata + loaded data
  const availableCountries = useMemo(() => {
    const set = new Set<string>();
    (filterOptions.countries || []).forEach((c) => {
      if (c && c.trim() && c.trim().toLowerCase() !== 'all') {
        set.add(c.trim());
      }
    });
    (res?.data || []).forEach((e) => {
      if (e.country && e.country.trim() && e.country.trim().toLowerCase() !== 'all') {
        set.add(e.country.trim());
      }
    });
    set.add('No Schedule');
    const list = Array.from(set).sort((a, b) => {
      if (a === 'No Schedule') return 1;
      if (b === 'No Schedule') return -1;
      return a.localeCompare(b);
    });
    return list.length > 0
      ? list
      : ['Taiwan', 'USA', 'Japan', 'India', 'Ireland', 'Chiayi', 'Arizona', 'No Schedule'];
  }, [filterOptions.countries, res?.data]);

  const totalItems = res?.total !== undefined ? res.total : filteredEngineers.length;
  const totalPages = res?.totalPages || 1;

  const handleOpenAddModal = () => {
    setSelectedEngineer(null);
    setFormData({
      name: '',
      goesBy: '',
      customerId: '',
      orbitId: '',
      level: 'NONE',
      joinDate: '',
      primaryTool: isVishay ? '' : 'Etch',
      moduleType: '',
      customerExperience: '',
      yearsExperience: '',
      status: 'Active',
      statusReason: '',
      email: '',
      phoneNumber: '',
      primarySiteId: '',
    });
    setFormErrors({});
    setApiError(null);
    setSuccessMessage(null);
    setIsAddEditModalOpen(true);
  };

  const handleOpenEditModal = (engineer: Engineer) => {
    setSelectedEngineer(engineer);
    const custExpVal =
      engineer.customerExperience !== undefined && engineer.customerExperience !== null && String(engineer.customerExperience).trim() !== ''
        ? String(engineer.customerExperience)
        : (engineer as any).customer_experience !== undefined && (engineer as any).customer_experience !== null
          ? String((engineer as any).customer_experience)
          : (engineer as any).lam_experience !== undefined && (engineer as any).lam_experience !== null
            ? String((engineer as any).lam_experience)
            : '';

    const indExpVal =
      engineer.yearsExperience !== undefined && engineer.yearsExperience !== null && String(engineer.yearsExperience).trim() !== ''
        ? String(engineer.yearsExperience)
        : (engineer as any).industry_experience !== undefined && (engineer as any).industry_experience !== null
          ? String((engineer as any).industry_experience)
          : '';

    setFormData({
      name: engineer.name,
      goesBy: engineer.goesBy || '',
      customerId: engineer.customerId || '',
      orbitId: engineer.orbitId,
      level: engineer.level,
      joinDate: engineer.joinDate || '',
      primaryTool: engineer.primaryTool || '',
      moduleType: engineer.moduleType || '',
      customerExperience: custExpVal,
      yearsExperience: indExpVal,
      status: engineer.status,
      statusReason: (engineer as any).statusReason || (engineer as any).resignationReason || (engineer as any).reason || '',
      email: engineer.email || '',
      phoneNumber: engineer.phoneNumber || '',
      primarySiteId: engineer.primarySiteId || '',
    });
    setFormErrors({});
    setApiError(null);
    setSuccessMessage(null);
    setIsAddEditModalOpen(true);
  };

  const handleOpenDeleteModal = (engineer: Engineer) => {
    setSelectedEngineer(engineer);
    setApiError(null);
    setIsDeleteModalOpen(true);
  };

  const validateForm = () => {
    const errors: Record<string, string> = {};
    if (!formData.name.trim()) errors.name = 'Engineer Name is required';
    if (!formData.orbitId.trim()) errors.orbitId = 'Orbit ID is required';
    if (isVishay && !formData.primaryTool.trim()) errors.primaryTool = 'Module is required';
    if (isVishay && !formData.primarySiteId) errors.primarySiteId = 'Assigned Fab is required';

    const isTerminated = formData.status === 'Resigned / Terminated' || formData.status === 'Resigned/Terminated';
    if (isTerminated && !formData.statusReason.trim()) {
      errors.statusReason = 'Reason for resignation or termination is required';
    }

    if (formData.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formData.email.trim())) {
      errors.email = 'Invalid email format';
    }

    if (formData.phoneNumber && !/^[+\d\s().-]{3,30}$/.test(formData.phoneNumber.trim())) {
      errors.phoneNumber = 'Phone number is invalid or too long (max 30 chars)';
    }

    setFormErrors(errors);
    return Object.keys(errors).length === 0;
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setApiError(null);
    setSuccessMessage(null);

    if (!validateForm()) return;

    const payload: Partial<Engineer> & { company_id?: string; statusReason?: string; resignationReason?: string } = {
      name: formData.name,
      goesBy: formData.goesBy,
      customerId: formData.customerId,
      orbitId: isVishay ? undefined : formData.orbitId,
      level: formData.level as any,
      joinDate: formData.joinDate,
      primaryTool: formData.primaryTool,
      moduleType: isVishay ? (formData.moduleType || null) : undefined,
      ...(isVishay ? {} : { customerExperience: formData.customerExperience ? String(formData.customerExperience) : undefined }),
      yearsExperience: formData.yearsExperience ? String(formData.yearsExperience) : undefined,
      status: formData.status as any,
      statusReason: formData.statusReason,
      resignationReason: formData.statusReason,
      email: formData.email,
      phoneNumber: formData.phoneNumber,
      primarySiteId: isVishay ? formData.primarySiteId : undefined,
    };

    if (selectedEngineer) {
      // Edit mode
      updateEngineerMutation.mutate(
        { id: selectedEngineer.id, data: payload },
        {
          onSuccess: () => {
            setSuccessMessage('Engineer updated successfully.');
            setTimeout(() => {
              setIsAddEditModalOpen(false);
              setSuccessMessage(null);
            }, 1000);
          },
          onError: (err: any) => {
            const msg = err.message || err.details?.detail || 'Failed to update engineer.';
            setApiError(msg);
          },
        }
      );
    } else {
      // Add mode
      payload.company_id = currentCompany.company_id || currentCompany.id;
      createEngineerMutation.mutate(payload, {
        onSuccess: () => {
          setSuccessMessage('Engineer created successfully.');
          setTimeout(() => {
            setIsAddEditModalOpen(false);
            setSuccessMessage(null);
          }, 1000);
        },
        onError: (err: any) => {
          const msg = err.message || err.details?.detail || 'Failed to create engineer.';
          setApiError(msg);
        },
      });
    }
  };

  const handleDelete = () => {
    if (!selectedEngineer) return;
    setApiError(null);

    if (isGlobalAdmin) {
      deleteEngineerMutation.mutate(selectedEngineer.id, {
        onSuccess: () => {
          setIsDeleteModalOpen(false);
          setSelectedEngineer(null);
          setApiError(null);
        },
        onError: (err: any) => {
          const msg = err.message || err.details?.detail || 'Failed to delete engineer.';
          setApiError(msg);
        },
      });
    } else {
      requestDeletionMutation.mutate(
        { engineerId: selectedEngineer.id, reason: deleteReason },
        {
          onSuccess: () => {
            setIsDeleteModalOpen(false);
            setSelectedEngineer(null);
            setDeleteReason('');
            setSuccessMessage('Engineer deletion request submitted for Global Admin review.');
            setTimeout(() => setSuccessMessage(null), 3000);
          },
          onError: (err: any) => {
            const msg = err.message || err.details?.detail || 'Failed to submit deletion request.';
            setApiError(msg);
          },
        }
      );
    }
  };

  const columns: Column<Engineer>[] = [
    {
      key: 'name',
      header: 'Engineer Name',
      sortable: true,
      render: (item) => (
        <div className="flex items-center space-x-3">
          {item.avatarUrl ? (
            <img
              src={item.avatarUrl}
              alt={item.name}
              onError={(e) => {
                (e.target as HTMLElement).style.display = 'none';
                const fallback = (e.target as HTMLElement).nextElementSibling;
                if (fallback) fallback.classList.remove('hidden');
              }}
              className="w-8 h-8 rounded-xl object-cover ring-1 ring-slate-200 dark:ring-slate-700 flex-shrink-0"
            />
          ) : null}
          <div
            className={`w-8 h-8 rounded-xl bg-sky-100 dark:bg-sky-950/60 text-sky-600 dark:text-sky-400 flex items-center justify-center font-bold border border-sky-200 dark:border-sky-800/60 flex-shrink-0 ${item.avatarUrl ? 'hidden' : ''
              }`}
          >
            <User className="w-4 h-4 text-sky-600 dark:text-sky-400" />
          </div>
          <div>
            <p className="font-semibold text-slate-900 dark:text-white hover:text-[var(--color-secondary)] transition-colors">
              {item.name}
            </p>
            <p className="text-[11px] text-slate-400">{item.email}</p>
          </div>
        </div>
      ),
    },
    {
      key: 'orbitId',
      header: 'Orbit ID',
      sortable: true,
      render: (item) => (
        <span className="font-mono text-xs font-semibold text-slate-500 dark:text-slate-400">
          {item.orbitId}
        </span>
      ),
    } as Column<Engineer>,
    ...(!isVishay ? [{
      key: 'customerId',
      header: 'Customer ID',
      sortable: true,
      render: (item: Engineer) => <span className="font-mono text-xs text-slate-500">{item.customerId}</span>,
    } as Column<Engineer>] : []),
    ...(isVishay ? [{
      key: 'assignedSiteCode',
      header: 'Assigned Fab',
      sortable: true,
      render: (item: Engineer) => (
        <div className="text-xs font-semibold text-slate-600 dark:text-slate-300">
          <div>{item.assignedSiteCode || 'Unassigned'}</div>
          {item.assignedSiteCode && (
            <div className="text-[10px] font-normal text-slate-400">
              {item.assignedSiteName} · {item.assignedSiteCountry}
            </div>
          )}
        </div>
      ),
    } as Column<Engineer>] : []),
    ...(isVishay ? [{
      key: 'operationalSiteCode',
      header: 'Current Operational Site',
      sortable: true,
      render: (item: Engineer) => (
        <div className="text-xs font-semibold text-slate-600 dark:text-slate-300">
          <div>{item.operationalSiteId ? (item.operationalSiteCode || 'Site unavailable') : 'No Scheduled Site'}</div>
          {item.operationalSiteId && <div className="text-[10px] font-normal text-slate-400">{item.operationalSiteName} · {item.operationalSiteCountry}</div>}
        </div>
      ),
    } as Column<Engineer>] : []),
    {
      key: 'status',
      header: 'Status',
      sortable: true,
      render: (item) => {
        const badgeColors: Record<string, string> = {
          Deployed: 'bg-emerald-50 text-emerald-600 border-emerald-100 dark:bg-emerald-950/40 dark:text-emerald-300 dark:border-emerald-900/40',
          Active: 'bg-slate-50 text-slate-500 border-slate-100 dark:bg-slate-800/60 dark:text-slate-300 dark:border-slate-700/60',
          'On Leave': 'bg-amber-50 text-amber-600 border-amber-100 dark:bg-amber-950/40 dark:text-amber-300 dark:border-amber-900/40',
          'In Transit': 'bg-purple-50 text-purple-600 border-purple-100 dark:bg-purple-950/40 dark:text-purple-300 dark:border-purple-900/40',
          Training: 'bg-slate-50 text-slate-500 border-slate-100 dark:bg-slate-900/40 dark:text-slate-400 dark:border-slate-800',
          'Resigned / Terminated': 'bg-rose-50 text-rose-600 border-rose-200 dark:bg-rose-950/40 dark:text-rose-300 dark:border-rose-900/40',
          'Resigned/Terminated': 'bg-rose-50 text-rose-600 border-rose-200 dark:bg-rose-950/40 dark:text-rose-300 dark:border-rose-900/40',
        };
        return (
          <span
            className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-semibold border ${badgeColors[item.status] || 'bg-slate-100 text-slate-700'
              }`}
          >
            <span className="w-1.5 h-1.5 rounded-full bg-current mr-1.5" />
            {item.status}
          </span>
        );
      },
    },
    {
      key: 'primaryTool',
      header: isVishay ? 'Module' : 'Primary Tool',
      sortable: true,
      render: (item) => (
        <div className="flex items-center space-x-1.5 text-xs text-slate-700 dark:text-slate-200">
          <Wrench className="w-3.5 h-3.5 text-slate-400" />
          <span className="truncate max-w-[160px]">{item.primaryTool}</span>
        </div>
      ),
    },
    ...(isVishay ? [{
      key: 'moduleType',
      header: 'Module Type',
      sortable: true,
      render: (item) => <span className="text-xs font-semibold text-slate-600 dark:text-slate-300">{item.moduleType || 'None'}</span>,
    } as Column<Engineer>] : []),
    {
      key: 'level',
      header: 'Competency Level',
      sortable: true,
      render: (item) => (
        <span className="text-xs font-medium text-slate-500 dark:text-slate-400">
          {item.level}
        </span>
      ),
    },
    ...(!isVishay ? [{
      key: 'customerExperience',
      header: 'Customer Exp',
      sortable: true,
      sortFn: (a, b) => {
        const parseExp = (v?: string | number | null) => {
          if (v === undefined || v === null) return 0;
          if (typeof v === 'number') return Number.isFinite(v) ? v : 0;
          const match = String(v).match(/-?\d+(?:\.\d+)?/);
          return match ? parseFloat(match[0]) : 0;
        };
        return parseExp(a.customerExperience) - parseExp(b.customerExperience);
      },
      render: (item) => (
        <span className="text-xs font-semibold text-slate-700 dark:text-slate-200">
          {item.customerExperience ?? 0}
        </span>
      ),
    } as Column<Engineer>] : []),
    {
      key: 'yearsExperience',
      header: 'Industry Exp',
      sortable: true,
      sortFn: (a, b) => {
        const parseExp = (v?: string | number | null) => {
          if (v === undefined || v === null) return 0;
          if (typeof v === 'number') return Number.isFinite(v) ? v : 0;
          const match = String(v).match(/-?\d+(?:\.\d+)?/);
          return match ? parseFloat(match[0]) : 0;
        };
        return parseExp(a.yearsExperience) - parseExp(b.yearsExperience);
      },
      render: (item) => (
        <span className="text-xs font-semibold text-slate-700 dark:text-slate-200">
          {item.yearsExperience ?? 0}
        </span>
      ),
    },
    {
      key: 'country',
      header: 'Country Location',
      sortable: true,
      render: (item) => (
        <div className="flex items-center space-x-1 text-xs text-slate-600 dark:text-slate-400">
          <MapPin className="w-3.5 h-3.5 text-slate-400" />
          <span>{item.country}</span>
        </div>
      ),
    },
    {
      key: 'actions',
      header: 'Actions',
      align: 'right',
      render: (item) => {
        const pendingReq = deletionRequests.find((r) => r.engineerId === item.id && r.status === 'PENDING');
        return (
          <div className="flex items-center space-x-2" onClick={(e) => e.stopPropagation()}>
            {canEdit && (
              <>
                <Button
                  size="sm"
                  variant="outline"
                  onClick={() => handleOpenEditModal(item)}
                  icon={<Edit className="w-3.5 h-3.5 text-blue-500" />}
                >
                  Edit
                </Button>
                {pendingReq ? (
                  canApproveDeletion ? (
                    <div className="flex items-center space-x-1.5">
                      <Button
                        size="sm"
                        variant="outline"
                        onClick={() => {
                          approveDeletionMutation.mutate(pendingReq.requestId, {
                            onSuccess: () => {
                              setSuccessMessage('Engineer deletion approved and record removed successfully.');
                              setTimeout(() => setSuccessMessage(null), 3000);
                              refetch();
                            },
                            onError: (err: any) => {
                              alert(err.message || err.details?.detail || 'Failed to approve deletion request.');
                            },
                          });
                        }}
                        loading={approveDeletionMutation.isPending}
                        icon={<Check className="w-3.5 h-3.5 text-emerald-600" />}
                        className="bg-emerald-50 text-emerald-700 border-emerald-200 hover:bg-emerald-100 dark:bg-emerald-950/60 dark:text-emerald-300 dark:border-emerald-800"
                      >
                        Approve Deletion
                      </Button>
                      <Button
                        size="sm"
                        variant="outline"
                        onClick={() => {
                          rejectDeletionMutation.mutate(
                            { requestId: pendingReq.requestId },
                            {
                              onSuccess: () => {
                                setSuccessMessage('Engineer deletion request rejected successfully.');
                                setTimeout(() => setSuccessMessage(null), 3000);
                                refetch();
                              },
                              onError: (err: any) => {
                                alert(err.message || err.details?.detail || 'Failed to reject deletion request.');
                              },
                            }
                          );
                        }}
                        loading={rejectDeletionMutation.isPending}
                        icon={<X className="w-3.5 h-3.5 text-rose-600" />}
                        className="bg-rose-50 text-rose-700 border-rose-200 hover:bg-rose-100 dark:bg-rose-950/60 dark:text-rose-300 dark:border-rose-800"
                      >
                        Reject
                      </Button>
                    </div>
                  ) : (
                    <span className="inline-flex items-center px-2.5 py-1 rounded-lg text-[11px] font-bold bg-amber-100 text-amber-900 border border-amber-300 dark:bg-amber-950/60 dark:text-amber-300 dark:border-amber-800">
                      <ShieldAlert className="w-3 h-3 mr-1 text-amber-600" />
                      Deletion Pending Approval
                    </span>
                  )
                ) : (
                  <Button
                    size="sm"
                    variant="outline"
                    onClick={() => handleOpenDeleteModal(item)}
                    icon={<Trash2 className="w-3.5 h-3.5 text-rose-500" />}
                  >
                    Delete
                  </Button>
                )}
              </>
            )}
          </div>
        );
      },
    },
  ];


  return (
    <div className="space-y-6">
      <PageHeader
        title="Field Engineer Operations Directory"
        subtitle="Manage semiconductor equipment field engineers, competency certifications, site deployments, and profiles."
        actions={
          <div className="flex flex-wrap items-center gap-2">
            <Button
              variant="outline"
              icon={<UserCheck className="w-4 h-4 text-emerald-600 dark:text-emerald-400" />}
              onClick={() => setIsMatchDrawerOpen(true)}
              className="bg-emerald-50 dark:bg-emerald-950/60 border-emerald-300 dark:border-emerald-800 text-emerald-800 dark:text-emerald-200 hover:bg-emerald-100"
            >
              Find Engineer for Deployment
            </Button>
            {canEdit && (
              <Button icon={<UserPlus className="w-4 h-4" />} onClick={handleOpenAddModal}>
                Add New Engineer
              </Button>
            )}
          </div>
        }
      />

      {/* Search Bar & Quick Filters Control Bar */}
      <div className="p-4 bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 rounded-2xl shadow-xs space-y-4">
        <div className="flex flex-col md:flex-row items-center justify-between gap-3">
          {/* Primary Upgraded Search Input */}
          <div className="relative flex-1 w-full">
            <Search className="w-4 h-4 absolute left-3.5 top-3 text-slate-400" />
            <input
              type="text"
              value={search}
              onChange={(e) => {
                setSearch(e.target.value);
                setPage(1);
              }}
              placeholder="Search by name, Orbit ID, company ID, goes by..."
              className="w-full pl-10 pr-10 py-2.5 text-xs bg-slate-50 dark:bg-slate-800/60 border border-slate-200 dark:border-slate-700 rounded-xl text-slate-900 dark:text-white placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-[var(--color-accent)] transition-all"
            />
            {search && (
              <button
                type="button"
                onClick={() => {
                  setSearch('');
                  setPage(1);
                }}
                className="absolute right-3.5 top-3 text-slate-400 hover:text-slate-600 transition-colors"
                title="Clear search"
              >
                <X className="w-4 h-4" />
              </button>
            )}
          </div>

          {/* Controls: Status Dropdown & Toggle Filters Button */}
          <div className="flex flex-wrap items-center gap-2 w-full md:w-auto justify-start sm:justify-end">
            <div className="w-36 flex-1 sm:flex-none">
              <Dropdown
                value={statusFilter}
                onChange={(e) => {
                  setStatusFilter(e.target.value);
                  setPage(1);
                }}
                options={['All', 'Active', 'Resigned / Terminated']}
              />
            </div>

            <button
              type="button"
              onClick={() => setIsFilterPanelOpen(!isFilterPanelOpen)}
              className={`flex items-center space-x-1.5 px-3.5 py-2 rounded-xl text-xs font-semibold border transition-all cursor-pointer ${isFilterPanelOpen || activeFiltersCount > 0
                ? 'bg-[var(--color-accent)]/10 text-[var(--color-primary)] border-[var(--color-accent)]/30 font-bold shadow-2xs'
                : 'bg-[#C1121F] text-white border-[#C1121F] hover:bg-[#a80f1b] shadow-xs'
                }`}
            >
              <SlidersHorizontal className="w-3.5 h-3.5" />
              <span>Filters</span>
              {activeFiltersCount > 0 && (
                <span className="w-4 h-4 rounded-full bg-[var(--color-primary)] text-white text-[10px] flex items-center justify-center font-bold">
                  {activeFiltersCount}
                </span>
              )}
              <ChevronDown className={`w-3.5 h-3.5 transition-transform duration-200 ${isFilterPanelOpen ? 'rotate-180' : ''}`} />
            </button>

            {activeFiltersCount > 0 && (
              <Button
                size="sm"
                variant="outline"
                onClick={handleClearFilters}
                icon={<RotateCcw className="w-3.5 h-3.5" />}
                className="text-xs"
              >
                Clear
              </Button>
            )}
          </div>
        </div>

        {/* Collapsible Advanced Search / Filters Panel */}
        {isFilterPanelOpen && (
          <div className="pt-4 border-t border-slate-100 dark:border-slate-800 space-y-4 animate-in fade-in slide-in-from-top-2 duration-200">
            <div className="flex items-center justify-between">
              <h4 className="text-xs font-bold uppercase tracking-wider text-slate-700 dark:text-slate-200 flex items-center space-x-1.5">
                <SlidersHorizontal className="w-3.5 h-3.5 text-[var(--color-accent)]" />
                <span>Advanced Search & Filters</span>
              </h4>
              <div className="flex items-center space-x-2">
                {activeFiltersCount > 0 && (
                  <button
                    type="button"
                    onClick={handleClearFilters}
                    className="text-[11px] font-semibold text-rose-500 hover:underline cursor-pointer"
                  >
                    Reset All Filters
                  </button>
                )}
              </div>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 items-start">
              {isVishay && (
                <div className="space-y-1">
                  <label className="block text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-400 mb-1">Assigned Fab</label>
                  <select
                    value={siteFilter}
                    onChange={(event) => { setSiteFilter(event.target.value); setPage(1); }}
                    className="w-full px-3 py-2 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-lg text-sm text-slate-800 dark:text-slate-100"
                  >
                    <option value="">All Fabs</option>
                    <option value="unassigned">Unassigned</option>
                    {sites.map((site) => <option key={site.site_id} value={site.site_id}>{site.site_code} — {site.site_name} ({site.country})</option>)}
                  </select>
                </div>
              )}
              {/* 1. Customer Experience Range Slider */}
              {!isVishay && <div className="space-y-2 p-3 bg-slate-50/70 dark:bg-slate-800/40 rounded-xl border border-slate-100 dark:border-slate-800">
                <div className="flex items-center justify-between text-xs">
                  <span className="font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-400">
                    Customer Experience
                  </span>
                  <span className="font-bold text-[var(--color-accent)] px-2 py-0.5 rounded bg-[var(--color-accent)]/10 border border-[var(--color-accent)]/20">
                    {currentCustomerMin} – {currentCustomerMax}
                  </span>
                </div>
                <div className="grid grid-cols-2 gap-2">
                  <div>
                    <span className="text-[10px] text-slate-400">Min: {currentCustomerMin} </span>
                    <input
                      type="range"
                      min={expBounds.customerMin}
                      max={expBounds.customerMax}
                      value={currentCustomerMin}
                      onChange={(e) => {
                        const val = Number(e.target.value);
                        setCustomerMin(val);
                        if (currentCustomerMax < val) {
                          setCustomerMax(val);
                        }
                        setPage(1);
                      }}
                      className="w-full accent-[var(--color-accent)] cursor-pointer"
                    />
                  </div>
                  <div>
                    <span className="text-[10px] text-slate-400">Max: {currentCustomerMax} </span>
                    <input
                      type="range"
                      min={expBounds.customerMin}
                      max={expBounds.customerMax}
                      value={currentCustomerMax}
                      onChange={(e) => {
                        const val = Number(e.target.value);
                        setCustomerMax(val);
                        if (currentCustomerMin > val) {
                          setCustomerMin(val);
                        }
                        setPage(1);
                      }}
                      className="w-full accent-[var(--color-accent)] cursor-pointer"
                    />
                  </div>
                </div>
                {(customerMin !== null || customerMax !== null) && (
                  <button
                    type="button"
                    onClick={() => {
                      setCustomerMin(null);
                      setCustomerMax(null);
                      setPage(1);
                    }}
                    className="text-[11px] text-[var(--color-accent)] hover:underline cursor-pointer font-medium"
                  >
                    Reset Customer Range
                  </button>
                )}
              </div>}

              {/* 2. Industry Experience Range Slider */}
              <div className="space-y-2 p-3 bg-slate-50/70 dark:bg-slate-800/40 rounded-xl border border-slate-100 dark:border-slate-800">
                <div className="flex items-center justify-between text-xs">
                  <span className="font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-400">
                    Industry Experience
                  </span>
                  <span className="font-bold text-[var(--color-accent)] px-2 py-0.5 rounded bg-[var(--color-accent)]/10 border border-[var(--color-accent)]/20">
                    {currentIndustryMin} – {currentIndustryMax}
                  </span>
                </div>
                <div className="grid grid-cols-2 gap-2">
                  <div>
                    <span className="text-[10px] text-slate-400">Min: {currentIndustryMin} </span>
                    <input
                      type="range"
                      min={expBounds.industryMin}
                      max={expBounds.industryMax}
                      value={currentIndustryMin}
                      onChange={(e) => {
                        const val = Number(e.target.value);
                        setIndustryMin(val);
                        if (currentIndustryMax < val) {
                          setIndustryMax(val);
                        }
                        setPage(1);
                      }}
                      className="w-full accent-[var(--color-accent)] cursor-pointer"
                    />
                  </div>
                  <div>
                    <span className="text-[10px] text-slate-400">Max: {currentIndustryMax} </span>
                    <input
                      type="range"
                      min={expBounds.industryMin}
                      max={expBounds.industryMax}
                      value={currentIndustryMax}
                      onChange={(e) => {
                        const val = Number(e.target.value);
                        setIndustryMax(val);
                        if (currentIndustryMin > val) {
                          setIndustryMin(val);
                        }
                        setPage(1);
                      }}
                      className="w-full accent-[var(--color-accent)] cursor-pointer"
                    />
                  </div>
                </div>
                {(industryMin !== null || industryMax !== null) && (
                  <button
                    type="button"
                    onClick={() => {
                      setIndustryMin(null);
                      setIndustryMax(null);
                      setPage(1);
                    }}
                    className="text-[11px] text-[var(--color-accent)] hover:underline cursor-pointer font-medium"
                  >
                    Reset Industry Range
                  </button>
                )}
              </div>

              {/* 3. Tool Module Searchable Multi-Select */}
              <div>
                <SearchableMultiSelect
                  label={isVishay ? 'Module' : 'Tool Module'}
                  placeholder="Search tool modules..."
                  options={isVishay ? VISHAY_MODULE_OPTIONS : filterOptions.tool_modules}
                  selectedValues={toolModules}
                  onChange={(selected) => {
                    setToolModules(selected);
                    setPage(1);
                  }}
                />
              </div>

              {/* 4. Tool Name Searchable Multi-Select */}
              <div>
                <SearchableMultiSelect
                  label="Tool Name"
                  placeholder="Search skill tool types..."
                  options={filterOptions.tool_names}
                  selectedValues={toolNames}
                  onChange={(selected) => {
                    setToolNames(selected);
                    setPage(1);
                  }}
                />
              </div>

              {/* 5. Current Country Select */}
              <div className="space-y-1">
                <label className="block text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-400 mb-1">
                  Current Country {countryFilter && countryFilter !== 'All' && <span className="text-[var(--color-accent)] font-bold">(1)</span>}
                </label>
                <select
                  value={countryFilter}
                  onChange={(e) => {
                    setCountryFilter(e.target.value);
                    setPage(1);
                  }}
                  className="w-full px-3 py-2 bg-white dark:bg-slate-900 border border-slate-200 dark:border-slate-800 rounded-lg text-sm text-slate-800 dark:text-slate-100 focus:outline-none focus:ring-2 focus:ring-[var(--color-accent)]"
                >
                  <option value="All">All Countries</option>
                  {availableCountries.map((c) => (
                    <option key={c} value={c}>
                      {c}
                    </option>
                  ))}
                </select>
              </div>

              {/* 6. Current Fab Searchable Multi-Select */}
              <div>
                <SearchableMultiSelect
                  label="Current Fab"
                  placeholder="Search customer fab sites..."
                  options={filterOptions.fabs}
                  selectedValues={fabs}
                  onChange={(selected) => {
                    setFabs(selected);
                    setPage(1);
                  }}
                />
              </div>
            </div>

            {/* Panel Bottom Action Bar */}
            <div className="flex items-center justify-between pt-3 border-t border-slate-100 dark:border-slate-800">
              <span className="text-xs text-slate-500">
                Showing <strong className="text-slate-900 dark:text-white">{totalItems}</strong> matching engineers
              </span>
              <div className="flex items-center space-x-2">
                <Button
                  size="sm"
                  variant="outline"
                  onClick={handleClearFilters}
                  disabled={activeFiltersCount === 0}
                >
                  Clear Filters
                </Button>
                <Button
                  size="sm"
                  onClick={() => setIsFilterPanelOpen(false)}
                >
                  Apply & Close
                </Button>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* Enterprise Data Table */}
      <Table
        columns={columns}
        data={filteredEngineers}
        isLoading={isLoading}
        isError={isError}
        onRetry={refetch}
        onRowClick={(item) => navigate(`/engineers/${item.id}`)}
        emptyTitle="No Engineers Found"
        emptyDescription="No field engineer records match your current filter parameters."
        hidePagination={true}
        sortKey={sortKey}
        sortDirection={sortDirection}
        onSortChange={(nextKey, nextDir) => {
          setSortKey(nextKey);
          setSortDirection(nextDir);
          setPage(1);
        }}
      />

      {/* Pagination Bar */}
      <div className="flex flex-col sm:flex-row items-center justify-between gap-4 p-4 bg-white dark:bg-slate-900 border border-slate-200/80 dark:border-slate-800 rounded-xl shadow-sm">
        <div className="text-xs text-slate-500 dark:text-slate-400">
          Showing <span className="font-semibold text-slate-700 dark:text-slate-200">{filteredEngineers.length > 0 ? (page - 1) * pageSize + 1 : 0}</span> to <span className="font-semibold text-slate-700 dark:text-slate-200">{Math.min(page * pageSize, totalItems)}</span> of <span className="font-semibold text-slate-700 dark:text-slate-200">{totalItems}</span> engineers
        </div>

        <div className="flex items-center space-x-3">
          <div className="flex items-center space-x-1.5 text-xs text-slate-500 dark:text-slate-400">
            <span>Per page:</span>
            <select
              value={pageSize}
              onChange={(e) => {
                setPageSize(Number(e.target.value));
                setPage(1);
              }}
              style={{
                backgroundColor: 'var(--color-surface-card, #FFFFFF)',
                borderColor: 'var(--color-border, #E2E8F0)',
                color: 'var(--color-text-primary, #27343A)',
              }}
              className="px-2.5 py-1 border rounded-lg font-medium focus:outline-none focus:ring-2 focus:ring-[var(--color-primary,#BE1727)]/20 cursor-pointer"
            >
              <option value={10}>10</option>
              <option value={20}>20</option>
              <option value={50}>50</option>
              <option value={100}>100</option>
            </select>
          </div>

          <div className="flex items-center space-x-1">
            <Button
              size="sm"
              variant="outline"
              disabled={page <= 1}
              onClick={() => setPage((p) => Math.max(1, p - 1))}
            >
              Previous
            </Button>

            <span className="px-3 py-1 text-xs font-semibold text-slate-700 dark:text-slate-200">
              Page {page} of {totalPages}
            </span>

            <Button
              size="sm"
              variant="outline"
              disabled={page >= totalPages}
              onClick={() => setPage((p) => Math.min(totalPages, p + 1))}
            >
              Next
            </Button>
          </div>
        </div>
      </div>

      {/* Add / Edit Modal */}
      <Modal
        isOpen={isAddEditModalOpen}
        onClose={() => {
          setIsAddEditModalOpen(false);
          setFormErrors({});
          setApiError(null);
          setSuccessMessage(null);
        }}
        title={selectedEngineer ? 'Edit Field Engineer' : 'Add New Field Engineer'}
        subtitle={selectedEngineer ? 'Update engineer competency profile.' : 'Onboard a new field engineer.'}
      >
        <form onSubmit={handleSubmit} className="space-y-4 max-h-[70vh] overflow-y-auto pr-1">
          {apiError && (
            <div className="p-3 rounded-lg bg-rose-50 border border-rose-200 text-rose-600 text-xs">
              {apiError}
            </div>
          )}
          {successMessage && (
            <div className="p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-600 text-xs">
              {successMessage}
            </div>
          )}

          {/* Read-Only Company Selection */}
          <div className="w-full flex flex-col space-y-1.5">
            <span className="text-xs font-semibold uppercase tracking-wider text-slate-600 dark:text-slate-400">
              Company Tenant Workspace
            </span>
            <div className="flex items-center space-x-2 px-3.5 py-2 rounded-lg border border-slate-200 dark:border-slate-800 bg-slate-50 dark:bg-slate-900/50 text-sm text-slate-500">
              <Building2 className="w-4 h-4 text-slate-400" />
              <span>{currentCompany.name} ({currentCompany.code})</span>
            </div>
          </div>

          <TextInput
            label="Engineer Name"
            value={formData.name}
            onChange={(e) => setFormData({ ...formData, name: e.target.value })}
            error={formErrors.name}
            required
          />

          <div className={isVishay ? 'grid grid-cols-1 gap-4' : 'grid grid-cols-2 gap-4'}>
            <TextInput
              label="Goes By"
              value={formData.goesBy}
              onChange={(e) => setFormData({ ...formData, goesBy: e.target.value })}
            />
            {!isVishay && (
              <TextInput
                label="Employee ID"
                value={formData.customerId}
                onChange={(e) => setFormData({ ...formData, customerId: e.target.value })}
              />
            )}
          </div>

          <div className="grid grid-cols-2 gap-4">
            <TextInput
              label="Orbit ID"
              value={formData.orbitId}
              onChange={(e) => setFormData({ ...formData, orbitId: e.target.value })}
              error={formErrors.orbitId}
              required
            />
            <Dropdown
              label="Competency Level"
              value={formData.level}
              onChange={(e) => setFormData({ ...formData, level: e.target.value })}
              options={COMPETENCY_LEVEL_OPTIONS.some((option) => option.value === formData.level)
                ? COMPETENCY_LEVEL_OPTIONS
                : [{ value: formData.level, label: `Existing: ${formData.level}` }, ...COMPETENCY_LEVEL_OPTIONS]}
            />
          </div>

          <div className="grid grid-cols-2 gap-4">
            <DatePicker
              label="Date of Joining"
              value={formData.joinDate}
              onChange={(e) => setFormData({ ...formData, joinDate: e.target.value })}
            />
            <Dropdown
              label={isVishay ? 'Module' : 'Primary Tool / Chamber'}
              value={formData.primaryTool}
              onChange={(e) => {
                const value = e.target.value;
                setFormData((previous) => ({ ...previous, primaryTool: value }));
                setFormErrors((previous) => ({ ...previous, primaryTool: '' }));
              }}
              options={isVishay ? [{ value: '', label: 'None' }, ...VISHAY_MODULE_OPTIONS] : ['Etch', 'SENSAI', 'Kiyo', 'Purion', 'ALTUS', 'CVD', 'ALD']}
              required={isVishay}
              error={formErrors.primaryTool}
            />
          </div>

          {isVishay && (
            <Dropdown
              label="Module Type"
              value={formData.moduleType}
              onChange={(e) => setFormData({ ...formData, moduleType: e.target.value })}
              options={MODULE_TYPE_OPTIONS}
            />
          )}

          {isVishay && (
            <Dropdown
              label="Assigned Fab"
              value={formData.primarySiteId}
              onChange={(e) => {
                const value = e.target.value;
                setFormData((previous) => ({ ...previous, primarySiteId: value }));
                setFormErrors((previous) => ({ ...previous, primarySiteId: '' }));
              }}
              options={[{ value: '', label: 'None' }, ...sites.map((site) => ({
                value: site.site_id,
                label: `${site.site_code} — ${site.country}`,
              }))]}
              required
              error={formErrors.primarySiteId}
            />
          )}

          <div className={isVishay ? 'grid grid-cols-1 gap-4' : 'grid grid-cols-2 gap-4'}>
            {!isVishay && <TextInput
              label="Customer Experience"
              placeholder="e.g. 1.5 or 1yr 5 months"
              value={formData.customerExperience}
              onChange={(e) => setFormData({ ...formData, customerExperience: e.target.value })}
              error={formErrors.customerExperience}
            />}
            <TextInput
              label="Industry Experience"
              placeholder="e.g. 3.5 or 3yr 6 months"
              value={formData.yearsExperience}
              onChange={(e) => setFormData({ ...formData, yearsExperience: e.target.value })}
              error={formErrors.yearsExperience}
            />
          </div>

          <div className="grid grid-cols-2 gap-4">
            <TextInput
              label="Email Address"
              type="email"
              value={formData.email}
              onChange={(e) => setFormData({ ...formData, email: e.target.value })}
              error={formErrors.email}
            />
            <TextInput
              label="Phone Number"
              value={formData.phoneNumber}
              onChange={(e) => setFormData({ ...formData, phoneNumber: e.target.value })}
              error={formErrors.phoneNumber}
            />
          </div>

          <Dropdown
            label="Status"
            value={formData.status}
            onChange={(e) => setFormData({ ...formData, status: e.target.value as any })}
            options={['Active', 'Resigned / Terminated']}
          />

          {(formData.status === 'Resigned / Terminated' || formData.status === 'Resigned/Terminated') && (
            <TextInput
              label="Reason for Resignation / Termination"
              placeholder="Enter detailed reason for resignation or termination..."
              value={formData.statusReason}
              onChange={(e) => setFormData({ ...formData, statusReason: e.target.value })}
              error={formErrors.statusReason}
              required
            />
          )}

          <div className="flex justify-end space-x-3 pt-4 border-t border-slate-100 dark:border-slate-800">
            <Button
              type="button"
              variant="outline"
              onClick={() => setIsAddEditModalOpen(false)}
            >
              Cancel
            </Button>
            <Button
              type="submit"
              loading={createEngineerMutation.isPending || updateEngineerMutation.isPending}
            >
              {createEngineerMutation.isPending || updateEngineerMutation.isPending
                ? (selectedEngineer ? 'Saving...' : 'Creating...')
                : (selectedEngineer ? 'Save Changes' : 'Create Engineer')}
            </Button>
          </div>
        </form>
      </Modal>

      {/* Global Admin Pending Deletion Requests Section */}
      {isGlobalAdmin && deletionRequests.filter(r => r.status === 'PENDING').length > 0 && (
        <div className="bg-amber-50 dark:bg-amber-950/30 border-2 border-amber-400 dark:border-amber-700/60 rounded-2xl p-5 shadow-lg space-y-4">
          <div className="flex items-center space-x-2 text-amber-900 dark:text-amber-200">
            <ShieldAlert className="w-5 h-5 text-amber-600 dark:text-amber-400" />
            <h3 className="text-base font-extrabold tracking-tight">
              PENDING ENGINEER DELETION REQUESTS ({deletionRequests.filter(r => r.status === 'PENDING').length})
            </h3>
          </div>
          <p className="text-xs text-amber-800 dark:text-amber-300">
            Managers have requested engineer deletions. Global Admin approval is required. Safe-deletion checks will verify 0 child records exist before proceeding.
          </p>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4 pt-2">
            {deletionRequests.filter(r => r.status === 'PENDING').map((req) => (
              <div
                key={req.requestId}
                className="bg-white dark:bg-slate-900 border border-amber-200 dark:border-amber-800/80 rounded-xl p-4 shadow-sm flex flex-col justify-between space-y-3"
              >
                <div className="space-y-1">
                  <div className="flex items-center justify-between">
                    <span className="font-bold text-sm text-slate-900 dark:text-white">
                      {req.engineerName} ({req.orbitId})
                    </span>
                    <span className="px-2 py-0.5 rounded-full text-[10px] font-mono font-bold bg-amber-100 text-amber-900 border border-amber-300">
                      PENDING REVIEW
                    </span>
                  </div>
                  <p className="text-xs text-slate-600 dark:text-slate-400">
                    Requested by: <strong>{req.requestedByName}</strong> ({req.companyName})
                  </p>
                  {req.reason && (
                    <p className="text-xs italic text-slate-500 dark:text-slate-400 bg-slate-50 dark:bg-slate-800 p-2 rounded-lg border border-slate-200 dark:border-slate-700">
                      "{req.reason}"
                    </p>
                  )}
                </div>

                <div className="flex items-center justify-end space-x-2 pt-2 border-t border-slate-100 dark:border-slate-800">
                  <Button
                    size="sm"
                    onClick={() => approveDeletionMutation.mutate(req.requestId)}
                    className="bg-emerald-600 hover:bg-emerald-700 text-white font-semibold text-xs px-3 py-1.5"
                    loading={approveDeletionMutation.isPending}
                    icon={<Check className="w-3.5 h-3.5" />}
                  >
                    Approve Delete
                  </Button>
                  <Button
                    size="sm"
                    variant="outline"
                    onClick={() => rejectDeletionMutation.mutate({ requestId: req.requestId, reviewComment: 'Rejected by Global Admin' })}
                    className="border-rose-300 text-rose-600 hover:bg-rose-50 text-xs px-3 py-1.5"
                    loading={rejectDeletionMutation.isPending}
                    icon={<X className="w-3.5 h-3.5" />}
                  >
                    Reject
                  </Button>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Delete Confirmation / Request Modal */}
      <Modal
        isOpen={isDeleteModalOpen}
        onClose={() => {
          setIsDeleteModalOpen(false);
          setApiError(null);
          setDeleteReason('');
        }}
        title={isGlobalAdmin ? "Delete Field Engineer" : "Request Engineer Deletion"}
        subtitle={isGlobalAdmin ? "Confirm permanent deletion of engineer record." : "Submit deletion request for Global Admin approval."}
      >
        <div className="space-y-4">
          {apiError && (
            <div className="p-3 rounded-lg bg-rose-50 border border-rose-200 text-rose-600 text-xs font-semibold">
              {apiError}
            </div>
          )}

          {isGlobalAdmin ? (
            <div className="p-3.5 rounded-xl bg-amber-50 dark:bg-amber-950/40 border border-amber-200 dark:border-amber-800/60 text-xs text-amber-900 dark:text-amber-200 space-y-2">
              <p className="font-bold flex items-center space-x-1.5 text-amber-800 dark:text-amber-300">
                <ShieldAlert className="w-4 h-4 text-amber-600" />
                <span>Cascading Deletion Confirmation</span>
              </p>
              <p>
                Deleting engineer <strong className="font-bold">{selectedEngineer?.name}</strong> ({selectedEngineer?.orbitId}) will permanently remove the engineer profile along with <strong>all associated child records</strong> (skills, schedules, visa details, leaves, travel arrangements, performance reviews, and linked user credentials).
              </p>
              <p className="font-semibold text-rose-700 dark:text-rose-400">
                Are you sure you want to proceed with deleting this engineer and all linked child data?
              </p>
            </div>
          ) : (
            <p className="text-xs text-slate-600 dark:text-slate-400">
              You are requesting deletion of engineer <strong className="text-slate-800 dark:text-slate-100">{selectedEngineer?.name}</strong> ({selectedEngineer?.orbitId}). This request will be submitted for Admin review.
            </p>
          )}

          {!isGlobalAdmin && (
            <div className="space-y-1">
              <label className="text-xs font-semibold text-slate-700 dark:text-slate-300">
                Reason for Deletion Request
              </label>
              <textarea
                rows={3}
                value={deleteReason}
                onChange={(e) => setDeleteReason(e.target.value)}
                placeholder="e.g. Employee offboarded or record created in error..."
                className="w-full px-3 py-2 text-xs bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 rounded-xl text-slate-900 dark:text-white placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-indigo-500"
              />
            </div>
          )}

          <div className="flex justify-end space-x-3 pt-4 border-t border-slate-100 dark:border-slate-800">
            <Button
              type="button"
              variant="outline"
              onClick={() => {
                setIsDeleteModalOpen(false);
                setApiError(null);
                setDeleteReason('');
              }}
            >
              Cancel
            </Button>
            <Button
              type="button"
              onClick={handleDelete}
              className="bg-rose-600 hover:bg-rose-700 text-white"
              loading={deleteEngineerMutation.isPending || requestDeletionMutation.isPending}
            >
              {deleteEngineerMutation.isPending || requestDeletionMutation.isPending
                ? (isGlobalAdmin ? 'Deleting...' : 'Submitting...')
                : (isGlobalAdmin ? 'Delete Engineer' : 'Submit Deletion Request')}
            </Button>
          </div>
        </div>
      </Modal>

      {/* Find Engineer for Deployment Drawer */}
      <FindEngineerMatchDrawer
        isOpen={isMatchDrawerOpen}
        onClose={() => setIsMatchDrawerOpen(false)}
      />
    </div>
  );
};


