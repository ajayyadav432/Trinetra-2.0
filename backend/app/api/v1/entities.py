from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from typing import Optional
import uuid

from app.core.database import get_db
from app.models import Handle, PGPKey, Wallet, Post, Persona, InfrastructureIndicator
from app.schemas import (
    HandleCreate,
    HandleResponse,
    PGPKeyCreate,
    PGPKeyResponse,
    WalletCreate,
    WalletResponse,
    PostCreate,
    PostResponse,
    PersonaCreate,
    PersonaResponse,
    InfrastructureIndicatorCreate,
    InfrastructureIndicatorResponse,
)

router = APIRouter(prefix="/entities", tags=["entities"])


# Handles
@router.post("/handles", response_model=HandleResponse, status_code=status.HTTP_201_CREATED)
async def create_handle(handle_in: HandleCreate, db: AsyncSession = Depends(get_db)):
    handle = Handle(**handle_in.model_dump())
    db.add(handle)
    await db.commit()
    await db.refresh(handle)
    return handle


@router.get("/handles", response_model=list[HandleResponse])
async def list_handles(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
):
    query = select(Handle).order_by(Handle.last_seen.desc()).offset((page - 1) * page_size).limit(page_size)
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/handles/{handle_id}", response_model=HandleResponse)
async def get_handle(handle_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Handle).where(Handle.id == handle_id))
    handle = result.scalar_one_or_none()
    if not handle:
        raise HTTPException(status_code=404, detail="Handle not found")
    return handle


# PGP Keys
@router.post("/pgp-keys", response_model=PGPKeyResponse, status_code=status.HTTP_201_CREATED)
async def create_pgp_key(key_in: PGPKeyCreate, db: AsyncSession = Depends(get_db)):
    key = PGPKey(**key_in.model_dump())
    db.add(key)
    await db.commit()
    await db.refresh(key)
    return key


@router.get("/pgp-keys", response_model=list[PGPKeyResponse])
async def list_pgp_keys(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
):
    query = select(PGPKey).order_by(PGPKey.last_seen.desc()).offset((page - 1) * page_size).limit(page_size)
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/pgp-keys/{key_id}", response_model=PGPKeyResponse)
async def get_pgp_key(key_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(PGPKey).where(PGPKey.id == key_id))
    key = result.scalar_one_or_none()
    if not key:
        raise HTTPException(status_code=404, detail="PGP Key not found")
    return key


# Wallets
@router.post("/wallets", response_model=WalletResponse, status_code=status.HTTP_201_CREATED)
async def create_wallet(wallet_in: WalletCreate, db: AsyncSession = Depends(get_db)):
    wallet = Wallet(**wallet_in.model_dump())
    db.add(wallet)
    await db.commit()
    await db.refresh(wallet)
    return wallet


@router.get("/wallets", response_model=list[WalletResponse])
async def list_wallets(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    chain: Optional[str] = None,
    db: AsyncSession = Depends(get_db),
):
    query = select(Wallet)
    if chain:
        query = query.where(Wallet.chain == chain)
    query = query.order_by(Wallet.last_seen.desc()).offset((page - 1) * page_size).limit(page_size)
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/wallets/{wallet_id}", response_model=WalletResponse)
async def get_wallet(wallet_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Wallet).where(Wallet.id == wallet_id))
    wallet = result.scalar_one_or_none()
    if not wallet:
        raise HTTPException(status_code=404, detail="Wallet not found")
    return wallet


# Posts
@router.post("/posts", response_model=PostResponse, status_code=status.HTTP_201_CREATED)
async def create_post(post_in: PostCreate, db: AsyncSession = Depends(get_db)):
    post = Post(**post_in.model_dump())
    db.add(post)
    await db.commit()
    await db.refresh(post)
    return post


@router.get("/posts", response_model=list[PostResponse])
async def list_posts(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    author_handle: Optional[str] = None,
    source_id: Optional[uuid.UUID] = None,
    db: AsyncSession = Depends(get_db),
):
    query = select(Post)
    if author_handle:
        query = query.where(Post.author_handle == author_handle)
    if source_id:
        query = query.where(Post.source_id == source_id)
    query = query.order_by(Post.observed_at.desc()).offset((page - 1) * page_size).limit(page_size)
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/posts/{post_id}", response_model=PostResponse)
async def get_post(post_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Post).where(Post.id == post_id))
    post = result.scalar_one_or_none()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post


# Personas
@router.post("/personas", response_model=PersonaResponse, status_code=status.HTTP_201_CREATED)
async def create_persona(persona_in: PersonaCreate, db: AsyncSession = Depends(get_db)):
    persona = Persona(**persona_in.model_dump())
    db.add(persona)
    await db.commit()
    await db.refresh(persona)
    return persona


@router.get("/personas", response_model=list[PersonaResponse])
async def list_personas(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
):
    query = select(Persona).order_by(Persona.confidence.desc()).offset((page - 1) * page_size).limit(page_size)
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/personas/{persona_id}", response_model=PersonaResponse)
async def get_persona(persona_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Persona).where(Persona.id == persona_id))
    persona = result.scalar_one_or_none()
    if not persona:
        raise HTTPException(status_code=404, detail="Persona not found")
    return persona


# Infrastructure Indicators
@router.post(
    "/infrastructure", response_model=InfrastructureIndicatorResponse, status_code=status.HTTP_201_CREATED
)
async def create_infrastructure(ind_in: InfrastructureIndicatorCreate, db: AsyncSession = Depends(get_db)):
    indicator = InfrastructureIndicator(**ind_in.model_dump())
    db.add(indicator)
    await db.commit()
    await db.refresh(indicator)
    return indicator


@router.get("/infrastructure", response_model=list[InfrastructureIndicatorResponse])
async def list_infrastructure(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    type: Optional[str] = None,
    db: AsyncSession = Depends(get_db),
):
    query = select(InfrastructureIndicator)
    if type:
        query = query.where(InfrastructureIndicator.type == type)
    query = query.order_by(InfrastructureIndicator.observed_at.desc()).offset((page - 1) * page_size).limit(page_size)
    result = await db.execute(query)
    return result.scalars().all()


@router.get("/infrastructure/{indicator_id}", response_model=InfrastructureIndicatorResponse)
async def get_infrastructure(indicator_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(InfrastructureIndicator).where(InfrastructureIndicator.id == indicator_id))
    indicator = result.scalar_one_or_none()
    if not indicator:
        raise HTTPException(status_code=404, detail="Infrastructure indicator not found")
    return indicator