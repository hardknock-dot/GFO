import React from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { CompanyProvider } from './context/CompanyContext';
import { ThemeProvider } from './context/ThemeContext';
import { AuthProvider } from './context/AuthContext';
import { UserProvider } from './context/UserContext';
import { SiteProvider } from './context/SiteContext';

import { AppLayout } from './components/layout/AppLayout';
import { LoginPage } from './pages/LoginPage';
import { EngineerLoginPage } from './pages/EngineerLoginPage';
import { PortalSelectionPage } from './pages/PortalSelectionPage';
import { CompanySelectionPage } from './pages/CompanySelectionPage';
import { DashboardPage } from './pages/DashboardPage';
import { ActiveFabsPage } from './pages/ActiveFabsPage';
import { UpcomingTravelPage } from './pages/UpcomingTravelPage';
import { AllDataPage } from './pages/AllDataPage';
import { EngineersPage } from './pages/EngineersPage';
import { EngineerProfilePage } from './pages/EngineerProfilePage';
import { SchedulePage } from './pages/SchedulePage';
import { ScheduleDetailPage } from './pages/ScheduleDetailPage';
import { ScheduleCommentsPage } from './pages/ScheduleCommentsPage';
import { TrainingOverviewPage } from './pages/TrainingOverviewPage';
import { TrainingAssessmentsPage } from './pages/TrainingAssessmentsPage';
import { TrainingRecordFormPage } from './pages/TrainingRecordFormPage';
import { TrainingRecordDetailPage } from './pages/TrainingRecordDetailPage';
import { TrainingAssessmentFormPage } from './pages/TrainingAssessmentFormPage';
import { TrainingAssessmentDetailPage } from './pages/TrainingAssessmentDetailPage';

import { SkillsPage } from './pages/SkillsPage';
import { IonSkillsPage } from './pages/IonSkillsPage';
import { TravelPage } from './pages/TravelPage';
import { VisaPage } from './pages/VisaPage';
import { PerformancePage } from './pages/PerformancePage';
import { LeavesPage } from './pages/LeavesPage';
import { PtoPage } from './pages/PtoPage';
import { MissedSchedulesPage } from './pages/MissedSchedulesPage';
import { ReportsPage } from './pages/ReportsPage';
import { UploadPage } from './pages/UploadPage';
import { OperationalAlertsPage } from './pages/OperationalAlertsPage';
import { SettingsPage } from './pages/SettingsPage';
import { ProfilePage } from './pages/ProfilePage';
import { UserManagementPage } from './pages/UserManagementPage';
import { SiteAccessPage } from './pages/SiteAccessPage';
import { DeleteRequestsPage } from './pages/DeleteRequestsPage';
import { NotFoundPage } from './pages/NotFoundPage';
import { ForbiddenPage } from './pages/ForbiddenPage';
import { ServerErrorPage } from './pages/ServerErrorPage';
import { OfflinePage } from './pages/OfflinePage';
import { ErrorBoundary } from './components/common/ErrorBoundary';

import { EngineerDashboardPage } from './pages/EngineerDashboardPage';
import { ClientPortalPage } from './pages/ClientPortalPage';

import {
  GuestRoute,
  ProtectedRoute,
  ManagerRoute,
  ViewerRoute,
  EngineerRoute,
  NonEngineerRoute,
  ClientRoute,
  RoleGuard,
} from './components/common/RouteGuards';

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      refetchOnWindowFocus: false,
      retry: 1,
    },
  },
});

export const App: React.FC = () => {
  return (
    <ErrorBoundary>
      <QueryClientProvider client={queryClient}>
        <CompanyProvider>
          <ThemeProvider>
            <AuthProvider>
              <UserProvider>
                <SiteProvider>
                  <BrowserRouter>
                  <Routes>
                    {/* Public Authentication Routes */}
                    <Route element={<GuestRoute />}>
                      <Route path="/" element={<PortalSelectionPage />} />
                      <Route path="/login" element={<PortalSelectionPage />} />
                      <Route path="/login/executive" element={<LoginPage />} />
                      <Route path="/login/engineer" element={<EngineerLoginPage />} />
                    </Route>

                    {/* Main App Layout Persistent Routes */}
                    <Route element={<ProtectedRoute />}>
                      <Route path="/company-selection" element={<CompanySelectionPage />} />

                      {/* Dedicated Client Read-Only Executive Presentation Portal */}
                      <Route element={<ClientRoute />}>
                        <Route path="/client" element={<ClientPortalPage />} />
                        <Route path="/client/companies/:companyId" element={<ClientPortalPage />} />
                      </Route>

                      <Route element={<AppLayout />}>
                        {/* Main Admin Legacy Redirect */}
                        <Route path="/admin" element={<Navigate to="/users" replace />} />
                        <Route path="/schedule/:id" element={<ScheduleDetailPage />} />

                        {/* Dedicated Engineer Self-Service Routes */}
                        <Route element={<EngineerRoute />}>
                          <Route path="/engineer/dashboard" element={<EngineerDashboardPage />} />
                          <Route path="/engineer/profile" element={<EngineerProfilePage />} />
                          <Route path="/ion-skills" element={<IonSkillsPage />} />
                        </Route>

                        {/* Non-Engineer / Company-Wide Administrative Routes */}
                        <Route element={<NonEngineerRoute />}>
                          <Route path="/dashboard" element={<DashboardPage />} />
                          <Route path="/all-data" element={<AllDataPage />} />

                          {/* Viewer & Operational Access */}
                          <Route element={<ViewerRoute />}>
                            <Route path="/engineers" element={<EngineersPage />} />
                            <Route path="/engineers/:id" element={<EngineerProfilePage />} />
                            <Route path="/schedule" element={<SchedulePage />} />
                            <Route path="/fabs" element={<ActiveFabsPage />} />
                            <Route path="/schedule-comments" element={<ScheduleCommentsPage />} />
                            <Route path="/skills" element={<SkillsPage />} />
                            <Route path="/ion-skills" element={<IonSkillsPage />} />

                            <Route path="/travel" element={<TravelPage />} />
                            <Route path="/travel-upcoming" element={<UpcomingTravelPage />} />
                            <Route path="/visa" element={<VisaPage />} />
                            <Route path="/performance" element={<PerformancePage />} />
                            <Route path="/leaves" element={<LeavesPage />} />
                            <Route path="/pto" element={<PtoPage />} />
                            <Route path="/missed-schedules" element={<MissedSchedulesPage />} />
                            <Route element={<RoleGuard allowedRoles={['Main Admin', 'Global Admin', 'Manager', 'Company Admin', 'Ops Executive', 'Resource Manager', 'Engineer', 'Field Engineer']} />}>
                              <Route path="/alerts" element={<OperationalAlertsPage />} />
                            </Route>
                            <Route element={<RoleGuard allowedRoles={['Main Admin', 'Global Admin', 'Manager', 'Company Admin', 'Ops Executive', 'Resource Manager', 'Fab Manager']} />}>
                              <Route path="/training" element={<TrainingOverviewPage />} />
                              <Route path="/training/assessments" element={<TrainingAssessmentsPage />} />
                              <Route path="/training/assessments/new" element={<TrainingAssessmentFormPage />} />
                              <Route path="/training/assessments/:id" element={<TrainingAssessmentDetailPage />} />
                              <Route path="/training/assessments/:id/edit" element={<TrainingAssessmentFormPage />} />
                              <Route path="/training/records/new" element={<TrainingRecordFormPage />} />
                              <Route path="/training/records/:id" element={<TrainingRecordDetailPage />} />
                            </Route>
                            <Route path="/reports" element={<ReportsPage />} />
                          </Route>

                          {/* Delete Requests: Accessible to Manager & Main Admin */}
                          <Route element={<RoleGuard allowedRoles={['Main Admin', 'Global Admin', 'Manager', 'Company Admin']} />}>
                            <Route path="/delete-requests" element={<DeleteRequestsPage />} />
                          </Route>

                          {/* Manager & Admin Upload */}
                          <Route element={<ManagerRoute />}>
                            <Route path="/upload" element={<UploadPage />} />
                          </Route>

                          {/* User Profile Page (Authenticated User Self-Service) */}
                          <Route path="/profile" element={<ProfilePage />} />

                          {/* Administrative access: user management, audit & settings */}
                          <Route element={<RoleGuard allowedRoles={['Main Admin', 'Global Admin', 'Manager', 'Company Admin']} />}>
                            <Route path="/settings" element={<SettingsPage />} />
                            <Route path="/site-access" element={<SiteAccessPage />} />
                          </Route>
                          <Route element={<RoleGuard allowedRoles={['Main Admin', 'Global Admin']} />}>
                            <Route path="/users" element={<UserManagementPage defaultTab="users" />} />
                            <Route path="/audit" element={<UserManagementPage defaultTab="audit" />} />
                          </Route>
                        </Route>

                        {/* Error Handling & Status Pages */}
                        <Route path="/403" element={<ForbiddenPage />} />
                        <Route path="/500" element={<ServerErrorPage />} />
                        <Route path="/offline" element={<OfflinePage />} />
                        <Route path="/404" element={<NotFoundPage />} />
                        <Route path="*" element={<Navigate to="/404" replace />} />
                      </Route>
                    </Route>
                  </Routes>
                  </BrowserRouter>
                </SiteProvider>
              </UserProvider>
            </AuthProvider>
          </ThemeProvider>
        </CompanyProvider>
      </QueryClientProvider>
    </ErrorBoundary>
  );
};

export default App;
