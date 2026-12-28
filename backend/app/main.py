import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.routers import (
    health, companies, engineers, skills, schedules, visa, travel,
    performance, leave, missed_schedule, dashboard, operational,
    reports, auth, users, upload, engineer_me, engineer_deletion_requests,
    admin, delete_requests, settings as settings_router, deployment_diary, company_theme,
    ion_skills, client, weekly_review, tier_progression, sites, pto, training,
)

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Initialize FastAPI Application
app = FastAPI(
    title="ORBIT Resource Management Portal API",
    version="1.0.0"
)

# Setup CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_origin_regex=r"https://.*\.vercel\.app|http://(localhost|127\.0\.0\.1)(:\d+)?",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers under prefix /api
app.include_router(health.router, prefix="/api")
app.include_router(auth.router, prefix="/api")
app.include_router(users.router, prefix="/api")
app.include_router(admin.router, prefix="/api")
app.include_router(delete_requests.router, prefix="/api")
app.include_router(engineer_me.router, prefix="/api")
app.include_router(engineer_deletion_requests.router, prefix="/api")
app.include_router(companies.router, prefix="/api")
app.include_router(engineers.router, prefix="/api")
app.include_router(skills.router, prefix="/api")
app.include_router(schedules.router, prefix="/api")
app.include_router(visa.router, prefix="/api")
app.include_router(travel.router, prefix="/api")
app.include_router(performance.router, prefix="/api")
app.include_router(leave.router, prefix="/api")
app.include_router(missed_schedule.router, prefix="/api")
app.include_router(dashboard.router, prefix="/api")
app.include_router(operational.router, prefix="/api")
app.include_router(reports.router, prefix="/api")
app.include_router(upload.router, prefix="/api")
app.include_router(settings_router.router, prefix="/api")
app.include_router(deployment_diary.router, prefix="/api")
app.include_router(company_theme.router, prefix="/api")
app.include_router(ion_skills.router, prefix="/api")
app.include_router(client.router, prefix="/api")
app.include_router(weekly_review.router, prefix="/api")
app.include_router(tier_progression.router, prefix="/api")
app.include_router(sites.router, prefix="/api")
app.include_router(pto.router, prefix="/api")
app.include_router(training.router, prefix="/api")


from fastapi.responses import JSONResponse

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    logger.error(
        "Unhandled server error on %s %s: %s",
        request.method,
        request.url.path,
        type(exc).__name__,
    )
    origin = request.headers.get("origin") or "*"
    headers = {
        "Access-Control-Allow-Origin": origin,
        "Access-Control-Allow-Credentials": "true",
        "Access-Control-Allow-Methods": "*",
        "Access-Control-Allow-Headers": "*",
    }
    return JSONResponse(
        status_code=500,
        content={"detail": "An internal server error occurred"},
        headers=headers
    )





@app.get("/")
def read_root():
    """
    Root endpoint redirecting or pointing to API docs.
    """
    return {
        "message": "Welcome to the ORBIT Resource Management Portal API. Please visit /docs for Swagger API documentation."
    }
