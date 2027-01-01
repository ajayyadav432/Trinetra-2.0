from app.api.v1 import cases, sources, observations, entities, candidate_links
from app.core.config import settings

api_router = None


def get_api_router():
    global api_router
    if api_router is None:
        from fastapi import APIRouter

        api_router = APIRouter(prefix=settings.API_V1_PREFIX)
        api_router.include_router(cases.router, prefix="/cases", tags=["cases"])
        api_router.include_router(sources.router, prefix="/sources", tags=["sources"])
        api_router.include_router(observations.router, prefix="/observations", tags=["observations"])
        api_router.include_router(entities.router, tags=["entities"])
        api_router.include_router(candidate_links.router, tags=["candidate-links"])
    return api_router