import React, { useEffect, useMemo, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import {
  ArrowLeft,
  Building2,
  Calendar,
  CheckCircle2,
  ClipboardCheck,
  GraduationCap,
  Info,
  Laptop,
  Layers,
  UserCheck,
  Users,
} from 'lucide-react';
import { useEngineers } from '../hooks/useEngineers';
import { useCompany } from '../context/CompanyContext';
import {
  useEngineerTrainingSummary,
  useTrainingMutations,
  useTrainingPrograms,
} from '../hooks/useTraining';
import type { TrainingStatus } from '../services/training';
import { PageHeader } from '../components/layout/PageHeader';
import { Button } from '../components/forms/Button';

const TRAINING_STATUS_OPTIONS: { value: TrainingStatus; label: string; hint: string }[] = [
  { value: 'NOT_STARTED', label: 'Not Started', hint: 'Record created, awaiting kickoff session' },
  { value: 'SCHEDULED', label: 'Scheduled', hint: 'Sessions planned with trainer' },
  { value: 'IN_PROGRESS', label: 'In Progress', hint: 'Engineer actively attending shift training' },
  { value: 'ON_HOLD', label: 'On Hold', hint: 'Temporarily paused due to schedule or readiness' },
  { value: 'COMPLETED', label: 'Completed', hint: 'Training completed (assessments stay independent)' },
];

export const TrainingRecordFormPage: React.FC = () => {
  const navigate = useNavigate();
  const { currentCompany, companies } = useCompany();

  const { data: engineersRes, isLoading: loadingEngineers } = useEngineers({ pageSize: 1000 });
  const engineers = engineersRes?.data || [];

  const [engineerId, setEngineerId] = useState('');
  const [engineerSearch, setEngineerSearch] = useState('');
  const [programId, setProgramId] = useState('');
  const [trainerName, setTrainerName] = useState('');
  const [trainingStatus, setTrainingStatus] = useState<TrainingStatus>('NOT_STARTED');
  const [startDate, setStartDate] = useState(() => new Date().toISOString().split('T')[0]);
  const [remarks, setRemarks] = useState('');
  const [error, setError] = useState<string | null>(null);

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

  // Retrieve existing training records for the selected engineer to read any existing laptop_issue_date
  const { data: engineerTrainingSummary, isLoading: loadingEngSummary } = useEngineerTrainingSummary(
    engineerId || undefined,
    Boolean(engineerId),
  );

  const existingLaptopIssueDate = useMemo(() => {
    const records = engineerTrainingSummary?.training_records || [];
    const withDate = records.find((r) => Boolean(r.laptop_issue_date));
    return withDate?.laptop_issue_date || null;
  }, [engineerTrainingSummary]);

  const { data: programs = [], isLoading: loadingPrograms } = useTrainingPrograms(derivedCompanyId);
  const { createRecord } = useTrainingMutations();

  // Default program to Shift Training when DB programs are loaded
  useEffect(() => {
    if (programs.length > 0 && !programId) {
      const shiftProg = programs.find((p) => p.name.toLowerCase().includes('shift')) || programs[0];
      setProgramId(shiftProg.id);
    }
  }, [programs, programId]);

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

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    if (!engineerId) {
      setError('Please select an existing engineer to link this training record.');
      return;
    }
    if (!trainerName.trim()) {
      setError('Please enter the assigned trainer name.');
      return;
    }
    if (!startDate) {
      setError('Please enter a training start date.');
      return;
    }
    try {
      const created = await createRecord.mutateAsync({
        engineer_id: engineerId,
        training_program_id: programId || undefined,
        trainer_name: trainerName.trim(),
        training_status: trainingStatus,
        start_date: startDate,
        remarks: remarks.trim() || undefined,
      });
      navigate(`/training/records/${created.id}`);
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Failed to create training record.');
    }
  };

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
        subtitle="Create an overarching Shift Training record linked to an existing engineer. Sessions and independent assessments are managed from the record detail workspace."
      />

      {/* Workflow Overview Stepper */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
        <div className="p-3.5 rounded-xl border border-[#BE1727]/30 bg-[#F9EDEE]/60 flex items-start gap-3">
          <div className="w-7 h-7 rounded-lg bg-[#BE1727] text-white flex items-center justify-center text-xs font-semibold shrink-0">
            1
          </div>
          <div className="min-w-0">
            <p className="text-xs font-semibold text-[#27343A]">Training Record</p>
            <p className="text-[11px] text-[#737D83] mt-0.5">
              Link engineer, assign trainer, program & kickoff date.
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
              Log multiple PRE_LAPTOP and POST_LAPTOP sessions.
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
        {/* Section 1: Engineer Selection & Derived Profile */}
        <section className="bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] overflow-hidden">
          <div className="px-5 py-3.5 border-b border-[var(--color-border)] bg-[var(--color-surface-subtle,#F8F9FA)] flex items-center gap-2.5">
            <Users className="w-4 h-4 text-[#BE1727]" />
            <div>
              <h2 className="text-sm font-semibold text-[#27343A]">1. Engineer Selection</h2>
              <p className="text-[11px] text-[#737D83]">
                Select an existing engineer record. Company access and identifiers are derived automatically — no duplicate records are created.
              </p>
            </div>
          </div>

          <div className="p-5 space-y-4">
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs">
              <div>
                <label className="block font-medium text-[#27343A] mb-1">Filter Engineers</label>
                <input
                  type="text"
                  value={engineerSearch}
                  onChange={(e) => setEngineerSearch(e.target.value)}
                  placeholder="Search by name, Orbit ID, LAM ID..."
                  className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)] bg-white focus:outline-none focus:border-[#BE1727]"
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
                  required
                  disabled={loadingEngineers}
                  className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)] bg-white focus:outline-none focus:border-[#BE1727] disabled:bg-slate-50"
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

            {/* Derived read-only profile context */}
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
          </div>
        </section>

        {/* Section 2: Program & Assignment */}
        <section className="bg-white border border-[var(--color-border)] rounded-xl shadow-[var(--shadow-card)] overflow-hidden">
          <div className="px-5 py-3.5 border-b border-[var(--color-border)] bg-[var(--color-surface-subtle,#F8F9FA)] flex items-center gap-2.5">
            <GraduationCap className="w-4 h-4 text-[#293E40]" />
            <div>
              <h2 className="text-sm font-semibold text-[#27343A]">2. Program & Assignment</h2>
              <p className="text-[11px] text-[#737D83]">
                Specify the training program, responsible trainer, current status, and start date.
              </p>
            </div>
          </div>

          <div className="p-5 grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
            <div>
              <label className="block font-medium text-[#27343A] mb-1">
                Training Program <span className="text-[#BE1727]">*</span>
              </label>
              <select
                value={programId}
                onChange={(e) => setProgramId(e.target.value)}
                disabled={loadingPrograms}
                className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)] bg-white focus:outline-none focus:border-[#BE1727]"
              >
                {programs.length === 0 ? (
                  <option value="">Shift Training</option>
                ) : (
                  programs.map((p) => (
                    <option key={p.id} value={p.id}>
                      {p.name}
                    </option>
                  ))
                )}
              </select>
              <p className="text-[11px] text-[#737D83] mt-1">
                Defaults to Shift Training for onboarding and floor readiness.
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
                className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)] bg-white focus:outline-none focus:border-[#BE1727]"
              />
              <p className="text-[11px] text-[#737D83] mt-1">
                Enter the full name of the trainer responsible for this engineer.
              </p>
            </div>

            <div>
              <label className="block font-medium text-[#27343A] mb-1">
                Training Status <span className="text-[#BE1727]">*</span>
              </label>
              <select
                value={trainingStatus}
                onChange={(e) => setTrainingStatus(e.target.value as TrainingStatus)}
                required
                className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)] bg-white focus:outline-none focus:border-[#BE1727]"
              >
                {TRAINING_STATUS_OPTIONS.map((opt) => (
                  <option key={opt.value} value={opt.value}>
                    {opt.label}
                  </option>
                ))}
              </select>
              <p className="text-[11px] text-[#737D83] mt-1">
                {TRAINING_STATUS_OPTIONS.find((o) => o.value === trainingStatus)?.hint}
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
                className="w-full h-9 px-3 rounded-lg border border-[var(--color-border)] bg-white focus:outline-none focus:border-[#BE1727]"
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
              placeholder="e.g., Engineer assigned to morning shift onboarding. Cleanroom safety session scheduled prior to laptop issuance..."
              className="w-full p-3 rounded-lg border border-[var(--color-border)] bg-white focus:outline-none focus:border-[#BE1727]"
            />
          </div>
        </section>

        {/* Submit Actions */}
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pt-1">
          <p className="text-[11px] text-[#737D83] flex items-center gap-1.5">
            <CheckCircle2 className="w-3.5 h-3.5 text-emerald-600" />
            After saving, you will be redirected to the Training Record Detail page to add sessions and assessments.
          </p>
          <div className="flex items-center gap-2.5 justify-end">
            <Button variant="outline" size="sm" type="button" onClick={() => navigate('/training')}>
              Cancel
            </Button>
            <Button type="submit" size="sm" loading={createRecord.isPending}>
              Create Training Record
            </Button>
          </div>
        </div>
      </form>
    </div>
  );
};
