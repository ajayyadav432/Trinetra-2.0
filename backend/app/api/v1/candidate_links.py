from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from typing import Optional
import uuid

from app.core.database import get_db
from app.models import CandidateLink, CandidateLinkStatus, ConfidenceBand
from app.schemas import (
    CandidateLinkCreate,
    CandidateLinkUpdate,
    CandidateLinkResponse,
    CandidateLinkListResponse,
)

router = APIRouter(prefix="/candidate-links", tags=["candidate-links"])


@router.post("", response_model=CandidateLinkResponse, status_code=status.HTTP_201_CREATED)
async def create_candidate_link(link_in: CandidateLinkCreate, db: AsyncSession = Depends(get_db)):
    link = CandidateLink(**link_in.model_dump())
    db.add(link)
    await db.commit()
    await db.refresh(link)
    return link


@router.get("", response_model=CandidateLinkListResponse)
async def list_candidate_links(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    case_id: Optional[uuid.UUID] = None,
    status: Optional[CandidateLinkStatus] = None,
    confidence_band: Optional[ConfidenceBand] = None,
    db: AsyncSession = Depends(get_db),
):
    query = select(CandidateLink)
    count_query = select(func.count(CandidateLink.id))

    if case_id:
        query = query.where(CandidateLink.case_id == case_id)
        count_query = count_query.where(CandidateLink.case_id == case_id)
    if status:
        query = query.where(CandidateLink.status == status)
        count_query = count_query.where(CandidateLink.status == status)
    if confidence_band:
        query = query.where(CandidateLink.confidence_band == confidence_band)
        count_query = count_query.where(CandidateLink.confidence_band == confidence_band)

    total = (await db.execute(count_query)).scalar_one()
    query = query.order_by(CandidateLink.score.desc()).offset((page - 1) * page_size).limit(page_size)
    result = await db.execute(query)
    items = result.scalars().all()

    return CandidateLinkListResponse(items=items, total=total, page=page, page_size=page_size)


@router.get("/{link_id}", response_model=CandidateLinkResponse)
async def get_candidate_link(link_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(CandidateLink).where(CandidateLink.id == link_id))
    link = result.scalar_one_or_none()
    if not link:
        raise HTTPException(status_code=404, detail="Candidate link not found")
    return link


@router.patch("/{link_id}", response_model=CandidateLinkResponse)
async def update_candidate_link(link_id: uuid.UUID, link_in: CandidateLinkUpdate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(CandidateLink).where(CandidateLink.id == link_id))
    link = result.scalar_one_or_none()
    if not link:
        raise HTTPException(status_code=404, detail="Candidate link not found")

    update_data = link_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(link, field, value)

    await db.commit()
    await db.refresh(link)
    return link


@router.delete("/{link_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_candidate_link(link_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(CandidateLink).where(CandidateLink.id == link_id))
    link = result.scalar_one_or_none()
    if not link:
        raise HTTPException(status_code=404, detail="Candidate link not found")

    await db.delete(link)
    await db.commit()