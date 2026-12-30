import React, { useMemo, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import {
  ArrowLeft,
  Building2,
  Calendar,
  Check,
  CheckCircle2,
  ClipboardCheck,
  GraduationCap,
  Info,
  Laptop,
  Layers,
  Search,
  UserCheck,
  Users,
  X,
} from 'lucide-react';
import { useEngineers } from '../hooks/useEngineers';
import { useCompany } from '../context/CompanyContext';
import {
  useEngineerTrainingSummary,
  useTrainingMutations,
} from '../hooks/useTraining';
import type { TrainingStatus } from '../services/training';
import { PageHeader } from '../components/layout/PageHeader';
import { Button } from '../components/forms/Button';
import { TrainingStatusBadge } from '../components/training/TrainingBadges';

const deriveTrainingStatusFromDate = (startDate: string): TrainingStatus => {
  if (!startDate) return 'NOT_STARTED';
  const todayStr = new Date().toISOString().split('T')[0];
  if (startDate > todayStr) return 'SCHEDULED';
  return 'IN_PROGRESS';
};

export const TrainingRecordFormPage: React.FC = () => {
  const navigate = useNavigate();
  const { currentCompany, companies } = useCompany();

  const { data: engineersRes, isLoading: loadingEngineers } = useEngineers({ pageSize: 1000 });
  const engineers = engineersRes?.data || [];

  const [isBulkMode, setIsBulkMode] = useState(false);
  const [engineerId, setEngineerId] = useState('');
  const [selectedEngineerIds, setSelectedEngineerIds] = useState<string[]>([]);
  const [engineerSearch, setEngineerSearch] = useState('');
  const [programName, setProgramName] = useState('Shift Training');
  const [trainerName, setTrainerName] = useState('');
  const [startDate, setStartDate] = useState(() => new Date().toISOString().split('T')[0]);
  const [remarks, setRemarks] = useState('');
  const [error, setError] = useState<string | null>(null);

  const autoTrainingStatus = useMemo(() => deriveTrainingStatusFromDate(startDate), [startDate]);

  const selectedEngineer = useMemo(
    () => engineers.find((e) => e.id === engineerId) || null,
    [engineers, engineerId],
  );

  const derivedCompanyId = selectedEngineer?.company_id || selectedEngineer?.companyId || undefined;

  const derivedCompanyName = useMemo(() => {
    if (!derivedCompanyId) {
      return currentCompany.id !== 'all-data' ? currentCompany.name : 'Derived from engineer';
    }
    const match = companies.find((c) => c.company_id === derivedCompanyId || c.id === derivedCompanyId);
    return match?.name || (currentCompany.company_id === derivedCompanyId ? currentCompany.name : 'Assigned Company');
  }, [derivedCompanyId, companies, currentCompany]);

  // Retrieve existing training records for the selected engineer (single mode) to read laptop_issue_date
  const { data: engineerTrainingSummary, isLoading: loadingEngSummary } = useEngineerTrainingSummary(
    !isBulkMode && engineerId ? engineerId : undefined,
    !isBulkMode && Boolean(engineerId),
  );

  const existingLaptopIssueDate = useMemo(() => {
    const records = engineerTrainingSummary?.training_records || [];
    const withDate = records.find((r) => Boolean(r.laptop_issue_date));
    return withDate?.laptop_issue_date || null;
  }, [engineerTrainingSummary]);

  const { createRecord, createRecordsBulk } = useTrainingMutations();

  const filteredEngineers = useMemo(() => {
    const q = engineerSearch.trim().toLowerCase();
    if (!q) return engineers;
    return engineers.filter(
      (e) =>
        e.name.toLowerCase().includes(q) ||
        (e.orbitId || '').toLowerCase().includes(q) ||
        (e.customerId || '').toLowerCase().includes(q),
    );
  }, [engineers, engineerSearch]);

  const toggleEngineer = (id: string) => {
    setSelectedEngineerIds((prev) =>
      prev.includes(id) ? prev.filter((item) => item !== id) : [...prev, id],
    );
  };

  const selectAllVisible = () => {
    const visibleIds = filteredEngineers.map((e) => e.id);
    setSelectedEngineerIds((prev) => Array.from(new Set([...prev, ...visibleIds])));
  };

  const clearSelection = () => {
    setSelectedEngineerIds([]);
  };

  const selectedEngineersList = useMemo(
    () => engineers.filter((e) => selectedEngineerIds.includes(e.id)),
    [engineers, selectedEngineerIds],
  );

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);

    if (!trainerName.trim()) {
      setError('Please enter the assigned trainer name.');
      return;
    }
    if (!startDate) {
      setError('Please enter a training start date.');
      return;
    }

    if (isBulkMode) {
      if (selectedEngineerIds.length === 0) {
        setError('Please select at least one engineer in the bulk selection board.');
        return;
      }
      try {
        await createRecordsBulk.mutateAsync({
          engineer_ids: selectedEngineerIds,
          program_name: programName.trim() || 'Shift Training',
          trainer_name: trainerName.trim(),
          training_status: autoTrainingStatus,
          start_date: startDate,
          remarks: remarks.trim() || undefined,
        });
        navigate('/training/assessments');
      } catch (err: any) {
        setError(err?.response?.data?.detail || 'Failed to create bulk training records.');
      }
      return;
    }

    if (!engineerId) {
      setError('Please select an existing engineer to link this training record.');
      return;
    }
    try {
      const created = await createRecord.mutateAsync({
        engineer_id: engineerId,
        program_name: programName.trim() || 'Shift Training',
        trainer_name: trainerName.trim(),
        training_status: autoTrainingStatus,
        start_date: startDate,
        remarks: remarks.trim() || undefined,
      });
      navigate(`/training/records/${created.id}`);
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Failed to create training record.');
    }
  };

  const isSubmitting = createRecord.isPending || createRecordsBulk.isPending;

  return (
    <div className="space-y-5 max-w-5xl mx-auto pb-10">
      <div className="flex items-center justify-between gap-3">
        <Button
          variant="outline"
          size="sm"
          icon={<ArrowLeft className="w-4 h-4" />}
          onClick={() => navigate('/training')}
        >
          Back to Training Overview
        </Button>
      </div>

      <PageHeader
        title="New Training Record"
        subtitle="Create an overarching Shift Training record for one engineer or bulk-assign multiple engineers in a single batch."
      />

      {/* Workflow Overview Stepper */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
        <div
          style={{
            borderColor: 'color-mix(in srgb, var(--color-primary, #BE1727) 30%, transparent)',
            backgroundColor: 'color-mix(in srgb, var(--color-primary, #BE1727) 6%, #FFFFFF)',
          }}
          className="p-3.5 rounded-xl border flex items-start gap-3"
        >
          <div
            style={{ backgroundColor: 'var(--color-primary, #BE1727)' }}
            className="w-7 h-7 rounded-lg text-white flex items-center justify-center text-xs font-semibold shrink-0"
          >
            1
          </div>
          <div className="min-w-0">
            <p className="text-xs font-semibold text-[#27343A]">Training Record</p>
            <p className="text-[11px] text-[#737D83] mt-0.5">
              Single or bulk select engineers, assign trainer & start date.
            </p>
          </div>
        </div>
        <div className="p-3.5 rounded-xl border border-[var(--color-border)] bg-white flex items-start gap-3">
          <div className="w-7 h-7 rounded-lg bg-slate-100 text-[#27343A] flex items-center justify-center text-xs font-semibold shrink-0">
            2
          </div>
          <div className="min-w-0">
            <p className="text-xs font-semibold text-[#27343A] flex items-center gap-1.5">
              <Layers className="w-3.5 h-3.5 text-[#8FAABD]" />
              Training Sessions
            </p>
            <p className="text-[11px] text-[#737D83] mt-0.5">
              Log individual sessions for each engineer record.
            </p>
          </div>
        </div>
        <div className="p-3.5 rounded-xl border border-[var(--color-border)] bg-white flex items-start gap-3">
          <div className="w-7 h-7 rounded-lg bg-slate-100 text-[#27343A] flex items-center justify-center text-xs font-semibold shrink-0">
            3
          </div>
          <div className="min-w-0">
            <p className="text-xs font-semibold text-[#27343A] flex items-center gap-1.5">
              <ClipboardCheck className="w-3.5 h-3.5 text-[#293E40]" />
              Assessments
            </p>
            <p className="text-[11px] text-[#737D83] mt-0.5">
              Create independent 7-criterion evaluations with auto RAG.
            </p>
          </div>
        </div>
      </div>

      {error && (
        <div className="p-3.5 rounded-xl bg-red-50 border border-red-200 text-xs text-[#BE1727] flex items-start gap-2">
          <Info className="w-4 h-4 shrink-0 mt-0.5" />
          <span>{error}</span>
        </div>
      )}

      <form onSubmit={handleSubmit} className="space-y-5">
        {/* Section 1: Engineer Selection (Single / Bulk Multi-Select Board) */}
        <section className="bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] overflow-hidden">
          <div className="px-5 py-3.5 border-b border-[var(--color-border)] bg-[var(--color-surface-subtle,#F8F9FA)] flex flex-col sm:flex-row sm:items-center justify-between gap-3">
            <div className="flex items-center gap-2.5">
              <Users className="w-4 h-4" style={{ color: 'var(--color-primary, #BE1727)' }} />
              <div>
                <h2 className="text-sm font-semibold text-[#27343A]">1. Engineer Selection</h2>
                <p className="text-[11px] text-[#737D83]">
                  {isBulkMode
                    ? 'Select multiple engineers — each engineer gets their own independent training record.'
                    : 'Select an existing engineer record. Company access and identifiers are derived automatically.'}
                </p>
              </div>
            </div>

            {/* Mode Switch Button */}
            <div className="inline-flex rounded-lg border border-[var(--color-border)] bg-white p-0.5 text-xs shrink-0 self-start sm:self-auto">
              <button
                type="button"
                onClick={() => {
                  setIsBulkMode(false);
                  setError(null);
                }}
                style={
                  !isBulkMode
                    ? { backgroundColor: 'var(--color-primary, #BE1727)', color: '#FFFFFF' }
                    : { color: '#737D83' }
                }
                className="px-3 py-1.5 rounded-md font-semibold transition-colors"
              >
                Single Engineer
              </button>
              <button
                type="button"
                onClick={() => {
                  setIsBulkMode(true);
                  setError(null);
                  if (engineerId && !selectedEngineerIds.includes(engineerId)) {
                    setSelectedEngineerIds([engineerId]);
                  }
                }}
                style={
                  isBulkMode
                    ? { backgroundColor: 'var(--color-primary, #BE1727)', color: '#FFFFFF' }
                    : { color: '#737D83' }
                }
                className="px-3 py-1.5 rounded-md font-semibold transition-colors inline-flex items-center gap-1.5"
              >
                <Users className="w-3.5 h-3.5" />
                Bulk Select Engineers
              </button>
            </div>
          </div>

          <div className="p-5 space-y-4">
            {!isBulkMode ? (
              <>
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs">
                  <div>
                    <label className="block font-medium text-[#27343A] mb-1">Filter Engineers</label>
                    <input
                      type="text"
                      value={engineerSearch}
                      onChange={(e) => setEngineerSearch(e.target.value)}
                      placeholder="Search by name, Orbit ID, LAM ID..."
                      className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)] bg-white focus:outline-none focus:border-[var(--color-primary,#BE1727)]"
                    />
                    <p className="text-[11px] text-[#737D83] mt-1">
                      Showing {filteredEngineers.length} of {engineers.length} engineers in your scope.
                    </p>
                  </div>
                  <div className="md:col-span-2">
                    <label className="block font-medium text-[#27343A] mb-1">
                      Engineer <span className="text-[#BE1727]">*</span>
                    </label>
                    <select
                      value={engineerId}
                      onChange={(e) => setEngineerId(e.target.value)}
                      required={!isBulkMode}
                      disabled={loadingEngineers}
                      className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)] bg-white focus:outline-none focus:border-[var(--color-primary,#BE1727)] disabled:bg-slate-50"
                    >
                      <option value="">
                        {loadingEngineers ? 'Loading engineers...' : '-- Select an existing engineer --'}
                      </option>
                      {filteredEngineers.map((eng) => (
                        <option key={eng.id} value={eng.id}>
                          {eng.name} ({eng.orbitId || 'No Orbit ID'}
                          {eng.customerId ? ` • LAM: ${eng.customerId}` : ''})
                        </option>
                      ))}
                    </select>
                    <p className="text-[11px] text-[#737D83] mt-1">
                      All training sessions and assessments will be linked directly to this engineer's UUID.
                    </p>
                  </div>
                </div>

                {selectedEngineer ? (
                  <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 pt-2">
                    <div className="p-3 rounded-lg border border-[var(--color-border)] bg-[#F8F9FA]">
                      <p className="text-[10px] font-medium uppercase tracking-wide text-[#737D83] flex items-center gap-1">
                        <Building2 className="w-3 h-3" /> Company (Derived)
                      </p>
                      <p className="text-xs font-semibold text-[#27343A] mt-1 truncate">{derivedCompanyName}</p>
                    </div>
                    <div className="p-3 rounded-lg border border-[var(--color-border)] bg-[#F8F9FA]">
                      <p className="text-[10px] font-medium uppercase tracking-wide text-[#737D83]">Orbit ID</p>
                      <p className="text-xs font-semibold text-[#27343A] mt-1 tabular-nums">
                        {selectedEngineer.orbitId || '—'}
                      </p>
                    </div>
                    <div className="p-3 rounded-lg border border-[var(--color-border)] bg-[#F8F9FA]">
                      <p className="text-[10px] font-medium uppercase tracking-wide text-[#737D83]">LAM ID</p>
                      <p className="text-xs font-semibold text-[#27343A] mt-1 tabular-nums">
                        {selectedEngineer.customerId || 'Pending'}
                      </p>
                    </div>
                    <div className="p-3 rounded-lg border border-[var(--color-border)] bg-[#F8F9FA]">
                      <p className="text-[10px] font-medium uppercase tracking-wide text-[#737D83] flex items-center gap-1">
                        <Laptop className="w-3 h-3" /> Laptop Issue Date (Read-Only)
                      </p>
                      <p className="text-xs font-semibold text-[#27343A] mt-1 tabular-nums">
                        {loadingEngSummary
                          ? 'Checking...'
                          : existingLaptopIssueDate || (
                              <span className="text-[#737D83] font-medium">Not issued</span>
                            )}
                      </p>
                    </div>
                  </div>
                ) : (
                  <div className="p-4 rounded-lg border border-dashed border-[var(--color-border)] bg-[#F8F9FA] text-center text-xs text-[#737D83]">
                    Select an engineer above to preview their derived company, identifiers, and existing laptop issuance status.
                  </div>
                )}

                {selectedEngineer && (engineerTrainingSummary?.training_records?.length || 0) > 0 && (
                  <div className="p-3 rounded-lg bg-amber-50 border border-amber-200 text-xs text-amber-900 flex items-start gap-2">
                    <Info className="w-4 h-4 shrink-0 mt-0.5 text-amber-700" />
                    <span>
                      This engineer already has{' '}
                      <strong>{engineerTrainingSummary!.training_records.length}</strong> training record(s). Creating a new record adds another overarching program record without altering existing records or assessments.
                    </span>
                  </div>
                )}
              </>
            ) : (
              /* BULK MULTI-SELECTION BOARD */
              <div className="space-y-3.5 text-xs">
                {/* Board Toolbar */}
                <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                  <div className="relative flex-1 max-w-md">
                    <Search className="w-3.5 h-3.5 text-[#737D83] absolute left-3 top-1/2 -translate-y-1/2" />
                    <input
                      type="text"
                      value={engineerSearch}
                      onChange={(e) => setEngineerSearch(e.target.value)}
                      placeholder="Search engineers by name, Orbit ID, or LAM ID..."
                      className="w-full h-9 pl-8 pr-3 rounded-lg border border-[var(--color-border)] bg-[#F8F9FA] focus:bg-white focus:outline-none focus:border-[var(--color-primary,#BE1727)]"
                    />
                  </div>
                  <div className="flex flex-wrap items-center gap-2">
                    <span
                      style={{
                        backgroundColor: 'color-mix(in srgb, var(--color-primary, #BE1727) 10%, transparent)',
                        color: 'var(--color-primary, #BE1727)',
                      }}
                      className="px-2.5 py-1 rounded-full font-semibold tabular-nums"
                    >
                      {selectedEngineerIds.length} selected
                    </span>
                    <Button
                      type="button"
                      size="sm"
                      variant="outline"
                      onClick={selectAllVisible}
                      disabled={filteredEngineers.length === 0}
                    >
                      Select All Visible ({filteredEngineers.length})
                    </Button>
                    <Button
                      type="button"
                      size="sm"
                      variant="outline"
                      onClick={clearSelection}
                      disabled={selectedEngineerIds.length === 0}
                    >
                      Clear
                    </Button>
                  </div>
                </div>

                {/* Selected Engineers Chip Strip */}
                {selectedEngineersList.length > 0 && (
                  <div className="flex flex-wrap gap-1.5 p-2.5 rounded-lg border border-[var(--color-border)] bg-[#F8F9FA]">
                    {selectedEngineersList.map((eng) => (
                      <span
                        key={eng.id}
                        className="inline-flex items-center gap-1.5 px-2 py-1 rounded-md bg-white border border-[var(--color-border)] text-[11px] font-medium text-[#27343A]"
                      >
                        <span>{eng.name}</span>
                        <button
                          type="button"
                          onClick={() => toggleEngineer(eng.id)}
                          className="text-[#737D83] hover:text-[#BE1727]"
                          aria-label={`Remove ${eng.name}`}
                        >
                          <X className="w-3 h-3" />
                        </button>
                      </span>
                    ))}
                  </div>
                )}

                {/* Multi-Selection Grid Board */}
                {loadingEngineers ? (
                  <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5">
                    {Array.from({ length: 6 }).map((_, i) => (
                      <div key={i} className="h-16 rounded-lg bg-slate-100 animate-pulse border border-[var(--color-border)]" />
                    ))}
                  </div>
                ) : filteredEngineers.length === 0 ? (
                  <div className="py-8 text-center rounded-lg border border-dashed border-[var(--color-border)] bg-[#F8F9FA] text-[#737D83]">
                    No engineers match "{engineerSearch}".
                  </div>
                ) : (
                  <div className="max-h-80 overflow-y-auto pr-1 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5">
                    {filteredEngineers.map((eng) => {
                      const isSelected = selectedEngineerIds.includes(eng.id);
                      return (
                        <button
                          key={eng.id}
                          type="button"
                          onClick={() => toggleEngineer(eng.id)}
                          style={
                            isSelected
                              ? {
                                  borderColor: 'var(--color-primary, #BE1727)',
                                  backgroundColor: 'color-mix(in srgb, var(--color-primary, #BE1727) 6%, #FFFFFF)',
                                }
                              : undefined
                          }
                          className={`text-left p-3 rounded-lg border transition-all flex items-start gap-2.5 ${
                            isSelected
                              ? 'shadow-xs'
                              : 'border-[var(--color-border)] bg-white hover:bg-[#F8F9FA]'
                          }`}
                        >
                          <div
                            style={
                              isSelected
                                ? {
                                    backgroundColor: 'var(--color-primary, #BE1727)',
                                    borderColor: 'var(--color-primary, #BE1727)',
                                  }
                                : undefined
                            }
                            className={`w-4 h-4 mt-0.5 rounded border flex items-center justify-center shrink-0 transition-colors ${
                              isSelected ? 'text-white' : 'border-slate-300 bg-white'
                            }`}
                          >
                            {isSelected && <Check className="w-3 h-3 stroke-[3]" />}
                          </div>
                          <div className="min-w-0 flex-1">
                            <p className="font-semibold text-[#27343A] truncate">{eng.name}</p>
                            <p className="text-[11px] text-[#737D83] truncate tabular-nums">
                              {eng.orbitId || 'No Orbit ID'}
                              {eng.customerId ? ` • LAM: ${eng.customerId}` : ''}
                            </p>
                          </div>
                        </button>
                      );
                    })}
                  </div>
                )}

                <p className="text-[11px] text-[#737D83] flex items-center gap-1.5">
                  <Info className="w-3.5 h-3.5 shrink-0" />
                  Each selected engineer will receive their own separate training record and session workspace with the program, trainer, start date, and remarks below.
                </p>
              </div>
            )}
          </div>
        </section>

        {/* Section 2: Program & Assignment */}
        <section className="bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] overflow-hidden">
          <div className="px-5 py-3.5 border-b border-[var(--color-border)] bg-[var(--color-surface-subtle,#F8F9FA)] flex items-center gap-2.5">
            <GraduationCap className="w-4 h-4 text-[#293E40]" />
            <div>
              <h2 className="text-sm font-semibold text-[#27343A]">2. Program & Assignment</h2>
              <p className="text-[11px] text-[#737D83]">
                Specify the training program, responsible trainer, and start date.
              </p>
            </div>
          </div>

          <div className="p-5 grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
            <div>
              <label className="block font-medium text-[#27343A] mb-1">
                Training Program <span className="text-[#BE1727]">*</span>
              </label>
              <input
                type="text"
                required
                value={programName}
                onChange={(e) => setProgramName(e.target.value)}
                placeholder="e.g., Shift Training"
                maxLength={150}
                className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)] bg-white focus:outline-none focus:border-[var(--color-primary,#BE1727)]"
              />
              <p className="text-[11px] text-[#737D83] mt-1">
                Enter the training program name (defaults to Shift Training).
              </p>
            </div>

            <div>
              <label className="block font-medium text-[#27343A] mb-1 flex items-center gap-1">
                <UserCheck className="w-3.5 h-3.5 text-[#8FAABD]" />
                Assigned Trainer <span className="text-[#BE1727]">*</span>
              </label>
              <input
                type="text"
                required
                value={trainerName}
                onChange={(e) => setTrainerName(e.target.value)}
                placeholder="e.g., Rahul Sharma"
                maxLength={150}
                className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)] bg-white focus:outline-none focus:border-[var(--color-primary,#BE1727)]"
              />
              <p className="text-[11px] text-[#737D83] mt-1">
                Enter the full name of the trainer responsible for {isBulkMode ? 'these engineers' : 'this engineer'}.
              </p>
            </div>

            <div>
              <label className="block font-medium text-[#27343A] mb-1">
                Training Status <span className="text-[10px] text-[#737D83] font-normal">(Auto)</span>
              </label>
              <div className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)] bg-[#F8F9FA] flex items-center justify-between">
                <TrainingStatusBadge status={autoTrainingStatus} />
                <span className="text-[10px] text-[#737D83]">Based on start date</span>
              </div>
              <p className="text-[11px] text-[#737D83] mt-1">
                Auto-updates: Not Started → Scheduled (future date) → In Progress (training period) → Completed (after assessment). Set On Hold in Edit.
              </p>
            </div>

            <div>
              <label className="block font-medium text-[#27343A] mb-1 flex items-center gap-1">
                <Calendar className="w-3.5 h-3.5 text-[#8FAABD]" />
                Training Start Date <span className="text-[#BE1727]">*</span>
              </label>
              <input
                type="date"
                required
                value={startDate}
                onChange={(e) => setStartDate(e.target.value)}
                className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)] bg-white focus:outline-none focus:border-[var(--color-primary,#BE1727)]"
              />
              <p className="text-[11px] text-[#737D83] mt-1">
                Official kickoff date for this shift training cycle.
              </p>
            </div>
          </div>
        </section>

        {/* Section 3: Remarks */}
        <section className="bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] overflow-hidden">
          <div className="px-5 py-3.5 border-b border-[var(--color-border)] bg-[var(--color-surface-subtle,#F8F9FA)]">
            <h2 className="text-sm font-semibold text-[#27343A]">3. Kickoff Remarks & Context</h2>
            <p className="text-[11px] text-[#737D83]">
              Optional notes regarding shift allocation, prerequisites, or focus areas.
            </p>
          </div>
          <div className="p-5 text-xs">
            <textarea
              rows={3}
              value={remarks}
              onChange={(e) => setRemarks(e.target.value)}
              placeholder="e.g., Engineers assigned to morning shift onboarding..."
              className="w-full p-3 rounded-lg border border-[var(--color-border)] bg-white focus:outline-none focus:border-[var(--color-primary,#BE1727)]"
            />
          </div>
        </section>

        {/* Submit Actions */}
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pt-1">
          <p className="text-[11px] text-[#737D83] flex items-center gap-1.5">
            <CheckCircle2 className="w-3.5 h-3.5 text-emerald-600" />
            {isBulkMode
              ? `Creates ${selectedEngineerIds.length} independent training record${selectedEngineerIds.length === 1 ? '' : 's'} and opens the Training Records list.`
              : 'After saving, you will be redirected to the Training Record Detail page to add sessions and assessments.'}
          </p>
          <div className="flex items-center gap-2.5 justify-end">
            <Button variant="outline" size="sm" type="button" onClick={() => navigate('/training')}>
              Cancel
            </Button>
            <Button type="submit" size="sm" loading={isSubmitting}>
              {isBulkMode
                ? `Create ${selectedEngineerIds.length} Training Record${selectedEngineerIds.length === 1 ? '' : 's'}`
                : 'Create Training Record'}
            </Button>
          </div>
        </div>
      </form>
    </div>
  );
};
