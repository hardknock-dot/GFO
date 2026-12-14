import React, { useState, useRef, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useCompany } from '../../context/CompanyContext';
import { useAuth } from '../../context/AuthContext';
import { useCompanyOperationalAlerts } from '../../hooks/useOperationalAlerts';
import { GlobalSearch } from '../common/GlobalSearch';
import {
  Building2,
  ChevronDown,
  LogOut,
  User as UserIcon,
  Users,
  FileText,
  Settings as SettingsIcon,
  Layers,
  Menu,
  Bell,
  AlertTriangle,
  Info,
  CheckCircle2,
  ArrowUpRight,
  ShieldAlert,
  Search,
  X,
  MapPin,
} from 'lucide-react';
import { switchCompanyTenant } from '../../services/company';
import type { OperationalAlert } from '../../services/operational';
import type { Company } from '../../types';
import { useSite } from '../../context/SiteContext';

interface HeaderProps {
  collapsed?: boolean;
  onToggleMobileSidebar?: () => void;
}

export const Header: React.FC<HeaderProps> = ({ collapsed = false, onToggleMobileSidebar }) => {
  const { currentCompany, companies, setCompany, reloadCompanies } = useCompany();
  const { user, logout, selectCompany, refreshUser } = useAuth();
  const { isVishay, sites, selectedSiteId, setSelectedSiteId, isLoading: sitesLoading } = useSite();
  const navigate = useNavigate();

  const [dropdownOpen, setDropdownOpen] = useState(false);
  const [companyMenuOpen, setCompanyMenuOpen] = useState(false);
  const [notifMenuOpen, setNotifMenuOpen] = useState(false);
  const [mobileSearchOpen, setMobileSearchOpen] = useState(false);

  const notifRef = useRef<HTMLDivElement>(null);
  const userMenuRef = useRef<HTMLDivElement>(null);
  const companyMenuRef = useRef<HTMLDivElement>(null);

  const isCompanyAccessible = (comp: Company): boolean => {
    if (user?.role === 'Main Admin' || user?.role === 'Global Admin') return true;
    const compId = (comp.company_id || comp.id || '').toLowerCase();
    const compCode = (comp.code || comp.short_name || '').toLowerCase();
    const compName = (comp.name || comp.company_name || '').toLowerCase();

    // all-data is reserved for global admins
    if (compId === 'all-data' || compCode === 'all') return false;

    const accessibleList = [
      ...(user?.accessibleCompanies || []),
      ...(user?.companies?.map((c: any) => c.company_id || c.id) || []),
      ...((user as any)?.accessible_company_ids || []),
      user?.currentCompanyId,
      (user as any)?.company_id,
    ]
      .filter(Boolean)
      .map((id: string) => String(id).toLowerCase());

    if (accessibleList.length === 0) {
      const currentId = (user?.currentCompanyId || (user as any)?.company_id || '').toLowerCase();
      return compId === currentId || compCode === currentId;
    }

    return accessibleList.includes(compId) || accessibleList.includes(compCode) || accessibleList.includes(compName);
  };

  const handleToggleCompanyMenu = () => {
    if (!companyMenuOpen) {
      if (refreshUser) refreshUser();
      if (reloadCompanies) reloadCompanies();
    }
    setCompanyMenuOpen(!companyMenuOpen);
  };

  // Fetch company-aware operational alerts derived from backend rule engine
  const activeCompanyId = currentCompany.id === 'all-data' ? undefined : (currentCompany.company_id || currentCompany.id);
  const { data: alertsRes, isLoading, isError } = useCompanyOperationalAlerts(activeCompanyId);
  const alerts: OperationalAlert[] = alertsRes || [];

  // Sort alerts by severity: critical -> warning -> info
  const sortedAlerts = [...alerts].sort((a, b) => {
    const sevOrder: Record<string, number> = { critical: 0, warning: 1, info: 2 };
    return (sevOrder[a.severity] ?? 2) - (sevOrder[b.severity] ?? 2);
  });

  const displayAlerts = sortedAlerts.slice(0, 10);
  const alertCount = alerts.length;

  // Close popovers on click outside
  useEffect(() => {
    const handleClickOutside = (e: MouseEvent) => {
      if (notifRef.current && !notifRef.current.contains(e.target as Node)) {
        setNotifMenuOpen(false);
      }
      if (userMenuRef.current && !userMenuRef.current.contains(e.target as Node)) {
        setDropdownOpen(false);
      }
      if (companyMenuRef.current && !companyMenuRef.current.contains(e.target as Node)) {
        setCompanyMenuOpen(false);
      }
    };
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  const handleAlertClick = (alert: OperationalAlert) => {
    setNotifMenuOpen(false);
    if (alert.engineer_id) {
      navigate(`/engineers/${alert.engineer_id}`);
    } else if (alert.schedule_id) {
      navigate('/schedule');
    } else {
      navigate('/dashboard');
    }
  };

  return (
    <header className={`fixed top-0 right-0 h-16 bg-white border-b border-[var(--color-border)] z-40 px-3 sm:px-6 flex items-center justify-between shadow-xs transition-all duration-300 ${collapsed ? 'left-0 md:left-16' : 'left-0 md:left-60'}`}>
      {/* Mobile Search Expanded Bar */}
      {mobileSearchOpen && (
        <div className="absolute inset-0 bg-white z-50 px-3 flex items-center justify-between gap-2 sm:hidden border-b border-[var(--color-border)]">
          <div className="flex-1">
            <GlobalSearch />
          </div>
          <button
            onClick={() => setMobileSearchOpen(false)}
            className="p-2 rounded-xl text-stone-600 hover:bg-black/5"
            aria-label="Close search"
          >
            <X className="w-5 h-5" />
          </button>
        </div>
      )}

      {/* Left: Mobile Menu Toggle & Tenant Switcher */}
      <div className="flex items-center space-x-1.5 sm:space-x-3 min-w-0">
        {onToggleMobileSidebar && (
          <button
            onClick={onToggleMobileSidebar}
            className="md:hidden p-2 rounded-xl text-stone-700 hover:bg-[var(--color-card)] transition-colors shrink-0"
            aria-label="Toggle mobile menu"
          >
            <Menu className="w-5 h-5" />
          </button>
        )}

        {/* Quick Tenant Switcher Dropdown */}
        <div className="relative" ref={companyMenuRef}>
          <button
            onClick={handleToggleCompanyMenu}
            className="flex items-center space-x-1.5 px-2.5 sm:px-3 py-1.5 rounded-xl text-xs font-semibold bg-[var(--color-card)] text-[var(--color-text-primary)] border border-[var(--color-border)] hover:bg-black/5 transition-colors shadow-2xs max-w-[150px] sm:max-w-none cursor-pointer"
          >
            <Building2 className="w-3.5 h-3.5 text-[var(--color-primary)] shrink-0" />
            <span className="font-semibold hidden sm:inline truncate">{currentCompany.name}</span>
            <span className="font-semibold sm:hidden truncate">{currentCompany.code}</span>
            <ChevronDown className="w-3.5 h-3.5 text-stone-400 ml-0.5 shrink-0" />
          </button>

          {companyMenuOpen && (
            <div className="absolute top-full left-0 mt-2 w-56 max-w-[calc(100vw-2rem)] bg-white border border-[var(--color-border)] rounded-xl shadow-xl z-50 py-1">
              <div className="px-3 py-2 border-b border-[var(--color-border)] text-[10px] font-semibold text-stone-400 uppercase tracking-wider flex items-center space-x-1">
                <Layers className="w-3 h-3" />
                <span>Select Company Workspace</span>
              </div>
              {companies
                .filter(isCompanyAccessible)
                .map((comp) => (
                  <button
                    key={comp.id}
                    onClick={async () => {
                      const targetId = comp.company_id || comp.id;
                      await switchCompanyTenant(targetId);
                      setCompany(targetId);
                      selectCompany(targetId);
                      setCompanyMenuOpen(false);
                      if (targetId === 'all-data') {
                        navigate('/all-data');
                      } else if (user?.role === 'Field Engineer' || user?.role === 'Engineer') {
                        navigate('/engineer/dashboard');
                      } else if (user?.role === 'Client') {
                        navigate('/client');
                      } else {
                        navigate('/dashboard');
                      }
                    }}
                    className={`w-full text-left px-3.5 py-2 text-xs flex items-center justify-between transition-colors cursor-pointer ${currentCompany.id === comp.id || currentCompany.company_id === comp.company_id
                        ? 'bg-[var(--color-card)] font-bold text-[var(--color-primary)]'
                        : 'text-stone-700 hover:bg-black/5'
                      }`}
                  >
                    <div className="flex items-center space-x-2 truncate">
                      <div
                        className="w-2 h-2 rounded-full shrink-0"
                        style={{ backgroundColor: comp.primaryColor || '#78B654' }}
                      />
                      <span className="truncate">{comp.name || comp.company_name}</span>
                    </div>
                    {(currentCompany.id === comp.id || currentCompany.company_id === comp.company_id) && (
                      <CheckCircle2 className="w-3.5 h-3.5 text-[var(--color-primary)] shrink-0 ml-1" />
                    )}
                  </button>
                ))}
            </div>
          )}
        </div>

        {isVishay && (
          <div className="flex items-center gap-1.5 rounded-xl border border-[var(--color-border)] bg-[var(--color-card)] px-2 py-1.5 max-w-[180px]">
            <MapPin className="w-3.5 h-3.5 text-[var(--color-primary)] shrink-0" />
            <select
              aria-label="Vishay site"
              value={selectedSiteId || ''}
              onChange={(event) => setSelectedSiteId(event.target.value || null)}
              disabled={sitesLoading || sites.length === 0}
              className="bg-transparent text-xs font-semibold text-[var(--color-text-primary)] outline-none max-w-[135px]"
            >
              {sites.length === 0 && <option value="">No authorized sites</option>}
              {sites.map((site) => (
                <option key={site.site_id} value={site.site_id}>{site.site_code} · {site.country}</option>
              ))}
            </select>
          </div>
        )}
      </div>

      {/* Global Center Search */}
      <div className="flex-1 max-w-lg mx-2 hidden sm:block">
        <GlobalSearch />
      </div>

      {/* Right User & Actions Area */}
      <div className="flex items-center space-x-1 sm:space-x-3 shrink-0">
        {/* Mobile Search Toggle Button */}
        <button
          onClick={() => setMobileSearchOpen(true)}
          className="sm:hidden p-2 rounded-xl text-stone-600 hover:bg-black/5 transition-colors"
          aria-label="Search"
        >
          <Search className="w-5 h-5 text-stone-600" />
        </button>

        {/* Company-Aware Operational Notification Bell */}
        {user?.role !== 'Viewer' && (
          <div className="relative" ref={notifRef}>
            <button
              onClick={() => setNotifMenuOpen(!notifMenuOpen)}
              className="relative p-2 rounded-xl text-stone-600 hover:bg-black/5 transition-colors"
              aria-label="Notifications"
            >
              <Bell className="w-5 h-5 text-stone-600" />
              {alertCount > 0 && (
                <span className="absolute top-1 right-1 px-1.5 py-0.5 text-[10px] font-bold leading-none text-white bg-rose-500 rounded-full ring-2 ring-white">
                  {alertCount > 99 ? '99+' : alertCount}
                </span>
              )}
            </button>

            {/* Notification Popover Dropdown */}
            {notifMenuOpen && (
              <div className="absolute right-0 top-full mt-2 w-[calc(100vw-2rem)] max-w-sm sm:w-96 bg-white border border-[var(--color-border)] rounded-2xl shadow-2xl z-50 overflow-hidden text-xs">
                {/* Header */}
                <div className="px-4 py-3 border-b border-[var(--color-border)] flex items-center justify-between bg-stone-50">
                  <div className="flex items-center space-x-2">
                    <ShieldAlert className="w-4 h-4 text-amber-500" />
                    <span className="font-bold text-stone-900">Operational Notifications</span>
                  </div>
                  {alertCount > 0 && (
                    <span className="px-2 py-0.5 text-[10px] font-semibold font-mono rounded-full bg-amber-100 text-amber-800">
                      {alertCount} Active
                    </span>
                  )}
                </div>

                {/* Alert List Container */}
                <div className="max-h-80 overflow-y-auto divide-y divide-stone-100">
                  {isLoading ? (
                    <div className="p-6 text-center text-stone-400">Loading alerts...</div>
                  ) : isError ? (
                    <div className="p-4 text-center text-rose-500">Unable to load notifications</div>
                  ) : displayAlerts.length === 0 ? (
                    <div className="p-8 text-center space-y-2">
                      <CheckCircle2 className="w-8 h-8 text-emerald-500 mx-auto" />
                      <p className="font-semibold text-stone-800">No operational alerts</p>
                      <p className="text-[11px] text-stone-400">Operational data is clean and consistent.</p>
                    </div>
                  ) : (
                    displayAlerts.map((alt) => (
                      <button
                        key={alt.id}
                        onClick={() => handleAlertClick(alt)}
                        className={`w-full text-left p-3.5 hover:bg-stone-50 transition-colors flex items-start space-x-3 ${alt.severity === 'warning' || alt.severity === 'critical'
                            ? 'bg-amber-50/30'
                            : ''
                          }`}
                      >
                        {alt.severity === 'warning' || alt.severity === 'critical' ? (
                          <AlertTriangle className="w-4 h-4 text-amber-600 flex-shrink-0 mt-0.5" />
                        ) : (
                          <Info className="w-4 h-4 text-stone-400 flex-shrink-0 mt-0.5" />
                        )}
                        <div className="flex-1 space-y-1 min-w-0">
                          <div className="flex items-center justify-between gap-1">
                            <p className="font-semibold text-stone-900 truncate">{alt.title}</p>
                            {currentCompany.id === 'all-data' && alt.company_name && (
                              <span className="text-[9px] px-1.5 py-0.5 rounded bg-stone-100 text-stone-600 font-mono font-medium flex-shrink-0">
                                {alt.company_name}
                              </span>
                            )}
                          </div>
                          <p className="text-[11px] text-stone-600 line-clamp-2 leading-tight">
                            {alt.message}
                          </p>
                        </div>
                      </button>
                    ))
                  )}
                </div>

                {/* Footer Link */}
                <div className="p-2.5 border-t border-[var(--color-border)] bg-stone-50 text-center">
                  <button
                    onClick={() => {
                      setNotifMenuOpen(false);
                      navigate('/alerts');
                    }}
                    className="text-xs font-semibold text-[var(--color-primary)] hover:underline inline-flex items-center"
                  >
                    <span>View all operational alerts ({alertCount})</span>
                    <ArrowUpRight className="w-3.5 h-3.5 ml-1" />
                  </button>
                </div>
              </div>
            )}
          </div>
        )}

        {/* User Profile Menu */}
        <div className="relative" ref={userMenuRef}>
          <button
            onClick={() => setDropdownOpen(!dropdownOpen)}
            className="flex items-center space-x-2 p-1.5 rounded-xl hover:bg-black/5 transition-colors focus:outline-none"
          >
            <div className="w-8 h-8 rounded-xl bg-[var(--color-primary)] text-white flex items-center justify-center font-bold text-xs shadow-2xs">
              {user?.name ? user.name.charAt(0).toUpperCase() : 'U'}
            </div>
            <div className="hidden md:flex flex-col text-left">
              <span className="text-xs font-semibold text-black">{user?.name}</span>
              <span className="text-[10px] text-black font-medium">{user?.role === 'Global Admin' ? 'Main Admin' : user?.role}</span>
            </div>
            <ChevronDown className="w-3.5 h-3.5 text-stone-400 hidden sm:block" />
          </button>

          {dropdownOpen && (
            <div className="absolute right-0 top-full mt-2 w-56 bg-white dark:bg-slate-900 border border-[var(--color-border)] rounded-xl shadow-xl z-50 py-1.5 text-xs text-black">
              <div className="px-3.5 py-2 border-b border-[var(--color-border)]">
                <p className="font-semibold text-black">{user?.name}</p>
                <p className="text-[11px] text-stone-600 truncate">{user?.email}</p>
              </div>

              {/* 1. My Profile */}
              <button
                onClick={() => {
                  setDropdownOpen(false);
                  navigate('/profile');
                }}
                className="w-full text-left px-3.5 py-2 hover:bg-[var(--color-card)] flex items-center space-x-2 text-black transition-colors font-medium"
              >
                <UserIcon className="w-4 h-4 text-[var(--color-primary)]" />
                <span>My Profile</span>
              </button>

              {/* 2. User Management (Authorized Admins Only) */}
              {(user?.role === 'Main Admin' || user?.role === 'Global Admin') && (
                <button
                  onClick={() => {
                    setDropdownOpen(false);
                    navigate('/users');
                  }}
                  className="w-full text-left px-3.5 py-2 hover:bg-[var(--color-card)] flex items-center space-x-2 text-black transition-colors font-medium"
                >
                  <Users className="w-4 h-4 text-[var(--color-primary)]" />
                  <span>User Management</span>
                </button>
              )}

              {/* Site Access (Vishay administrators only) */}
              {(['Main Admin', 'Global Admin', 'Manager', 'Company Admin'] as string[]).includes(user?.role || '') && (
                <button
                  onClick={() => {
                    setDropdownOpen(false);
                    navigate('/site-access');
                  }}
                  className="w-full text-left px-3.5 py-2 hover:bg-[var(--color-card)] flex items-center space-x-2 text-black transition-colors font-medium"
                >
                  <MapPin className="w-4 h-4 text-[var(--color-primary)]" />
                  <span>Site Access</span>
                </button>
              )}

              {(['Main Admin', 'Global Admin', 'Manager', 'Company Admin', 'Fab Manager', 'Ops Executive', 'Resource Manager'] as string[]).includes(user?.role || '') && (
                <button
                  onClick={() => {
                    setDropdownOpen(false);
                    navigate('/engineer-transfers');
                  }}
                  className="w-full text-left px-3.5 py-2 hover:bg-[var(--color-card)] flex items-center space-x-2 text-black transition-colors font-medium"
                >
                  <MapPin className="w-4 h-4 text-[var(--color-primary)]" />
                  <span>Transfer Requests</span>
                </button>
              )}

              {/* 3. Audit (Authorized Admins Only) */}
              {(user?.role === 'Main Admin' || user?.role === 'Global Admin') && (
                <button
                  onClick={() => {
                    setDropdownOpen(false);
                    navigate('/audit');
                  }}
                  className="w-full text-left px-3.5 py-2 hover:bg-[var(--color-card)] flex items-center space-x-2 text-black transition-colors font-medium"
                >
                  <FileText className="w-4 h-4 text-[var(--color-primary)]" />
                  <span>Audit</span>
                </button>
              )}

              {/* 4. Settings */}
              {user?.role !== 'Viewer' && (
                <button
                  onClick={() => {
                    setDropdownOpen(false);
                    navigate('/settings');
                  }}
                  className="w-full text-left px-3.5 py-2 hover:bg-[var(--color-card)] flex items-center space-x-2 text-black transition-colors font-medium"
                >
                  <SettingsIcon className="w-4 h-4 text-[var(--color-primary)]" />
                  <span>Settings</span>
                </button>
              )}

              <div className="border-t border-[var(--color-border)] my-1" />

              {/* 5. Sign Out */}
              <button
                onClick={() => {
                  setDropdownOpen(false);
                  logout();
                  navigate('/');
                }}
                className="w-full text-left px-3.5 py-2 hover:bg-rose-50 text-rose-600 dark:text-rose-400 flex items-center space-x-2 font-medium transition-colors"
              >
                <LogOut className="w-4 h-4" />
                <span>Sign Out</span>
              </button>
            </div>
          )}
        </div>
      </div>
    </header>
  );
};
