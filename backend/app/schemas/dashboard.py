from typing import List, Optional
from pydantic import BaseModel, ConfigDict

class KPIStats(BaseModel):
    total_engineers: int
    deployed_engineers: int
    utilization_rate: float
    upcoming_travel_count: int
    expiring_visas_count: int
    active_projects_count: int
    distinct_fabs_count: int = 0
    engineers_on_fabs_count: int = 0

class DeploymentTrendMonth(BaseModel):
    month: str
    Deployed: int
    Active: int
    OnLeave: int

class StatusDistributionItem(BaseModel):
    name: str
    value: int
    color: str

class CountryDistributionItem(BaseModel):
    name: str
    value: int

class RecentActivityItem(BaseModel):
    id: str
    name: str
    avatarUrl: Optional[str] = None
    assignedSite: Optional[str] = None
    primaryTool: Optional[str] = None
    country: Optional[str] = None
    timeAgo: str

class ActionChecklistItem(BaseModel):
    id: str
    type: str  # 'visa' | 'travel'
    title: str
    subtitle: str
    actionText: str
    targetRoute: str

class DashboardMetricsResponse(BaseModel):
    kpi: KPIStats
    deployment_trend: List[DeploymentTrendMonth]
    status_distribution: List[StatusDistributionItem]
    country_distribution: List[CountryDistributionItem]
    recent_activity: List[RecentActivityItem]
    action_checklist: List[ActionChecklistItem]

    model_config = ConfigDict(from_attributes=True)


class FabSummaryItem(BaseModel):
    fab_key: str
    fab_name: str
    country: Optional[str] = None
    fab_city: Optional[str] = None
    total_deployments: int
    active_deployments: int
    distinct_engineers: int
    active_distinct_engineers: int
    is_active: bool


class ActiveFabsSummaryResponse(BaseModel):
    total_fabs: int
    active_fabs: int
    total_deployments: int
    active_deployments: int
    total_distinct_engineers: int
    fabs: List[FabSummaryItem]

    model_config = ConfigDict(from_attributes=True)
