from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from typing import Optional
import uuid

from app.core.database import get_db
from app.models import Observation, ObservationStatus
from app.schemas import (
    ObservationCreate,
    ObservationUpdate,
    ObservationResponse,
    ObservationListResponse,
)

router = APIRouter()


@router.post("", response_model=ObservationResponse, status_code=status.HTTP_201_CREATED)
async def create_observation(obs_in: ObservationCreate, db: AsyncSession = Depends(get_db)):
    existing = await db.execute(
        select(Observation).where(Observation.observation_id == obs_in.observation_id)
    )
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Observation ID already exists")

    observation = Observation(**obs_in.model_dump())
    db.add(observation)
    await db.commit()
    await db.refresh(observation)
    return observation


@router.get("", response_model=ObservationListResponse)
async def list_observations(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    case_id: Optional[uuid.UUID] = None,
    source_id: Optional[uuid.UUID] = None,
    status: Optional[ObservationStatus] = None,
    db: AsyncSession = Depends(get_db),
):
    query = select(Observation)
    count_query = select(func.count(Observation.id))

    if case_id:
        query = query.where(Observation.case_id == case_id)
        count_query = count_query.where(Observation.case_id == case_id)
    if source_id:
        query = query.where(Observation.source_id == source_id)
        count_query = count_query.where(Observation.source_id == source_id)
    if status:
        query = query.where(Observation.status == status)
        count_query = count_query.where(Observation.status == status)

    total = (await db.execute(count_query)).scalar_one()
    query = query.order_by(Observation.observed_at.desc()).offset((page - 1) * page_size).limit(page_size)
    result = await db.execute(query)
    items = result.scalars().all()

    return ObservationListResponse(items=items, total=total, page=page, page_size=page_size)


@router.get("/{observation_id}", response_model=ObservationResponse)
async def get_observation(observation_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Observation).where(Observation.id == observation_id))
    observation = result.scalar_one_or_none()
    if not observation:
        raise HTTPException(status_code=404, detail="Observation not found")
    return observation


@router.patch("/{observation_id}", response_model=ObservationResponse)
async def update_observation(
    observation_id: uuid.UUID, obs_in: ObservationUpdate, db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Observation).where(Observation.id == observation_id))
    observation = result.scalar_one_or_none()
    if not observation:
        raise HTTPException(status_code=404, detail="Observation not found")

    update_data = obs_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(observation, field, value)

    await db.commit()
    await db.refresh(observation)
    return observation


@router.delete("/{observation_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_observation(observation_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Observation).where(Observation.id == observation_id))
    observation = result.scalar_one_or_none()
    if not observation:
        raise HTTPException(status_code=404, detail="Observation not found")

    await db.delete(observation)
    await db.commit()