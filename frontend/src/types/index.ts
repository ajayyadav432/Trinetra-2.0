export interface BaseEntity {
  id: string
  created_at: string
  updated_at: string
}

export type CaseStatus = 'open' | 'active' | 'closed' | 'archived'

export interface Case extends BaseEntity {
  case_id: string
  title: string
  description: string | null
  status: CaseStatus
  analyst_id: string | null
  date_range_start: string | null
  date_range_end: string | null
  scoring_version: string
}

export type SourceType = 'api' | 'crawler' | 'feed' | 'manual' | 'synthetic'
export type SourceReliability = 'high' | 'medium' | 'low' | 'unknown'

export interface Source extends BaseEntity {
  source_id: string
  name: string
  type: SourceType
  description: string | null
  reliability: SourceReliability
  configuration: Record<string, unknown>
  last_successful_run: string | null
  last_error: string | null
  is_active: boolean
  terms_url: string | null
}

export type ObservationStatus = 'raw' | 'normalized' | 'deduplicated' | 'entities_extracted' | 'processed' | 'error'

export interface Observation extends BaseEntity {
  observation_id: string
  case_id: string
  source_id: string
  raw_hash: string
  content: string
  content_ref: string | null
  observed_at: string
  status: ObservationStatus
  normalization_version: string
  metadata: Record<string, unknown>
  error_message: string | null
}

export type EntityType = 'handle' | 'pgp_key' | 'wallet' | 'post' | 'persona' | 'infrastructure'

export interface Entity extends BaseEntity {
  entity_id: string
  observation_id: string
  type: EntityType
  value: string
  normalized_value: string | null
  source_offset_start: number | null
  source_offset_end: number | null
  confidence: number
  metadata: Record<string, unknown>
}

export interface Handle extends BaseEntity {
  handle_id: string
  normalized_handle: string
  aliases: string[]
  source_references: string[]
  first_seen: string
  last_seen: string
  metadata: Record<string, unknown>
}

export interface PGPKey extends BaseEntity {
  key_id: string
  fingerprint: string
  key_type: string | null
  key_size: number | null
  user_ids: string[]
  first_seen: string
  last_seen: string
  source_references: string[]
  metadata: Record<string, unknown>
}

export interface Wallet extends BaseEntity {
  wallet_id: string
  address_hash: string
  display_address: string
  chain: string
  first_seen: string
  last_seen: string
  source_references: string[]
  metadata: Record<string, unknown>
}

export interface Post extends BaseEntity {
  post_id: string
  text_ref: string | null
  content: string
  author_handle: string | null
  observed_at: string
  source_id: string
  language: string
  stylometry_features: Record<string, unknown>
  embedding: number[] | null
  metadata: Record<string, unknown>
}

export interface Persona extends BaseEntity {
  persona_id: string
  name: string | null
  feature_profile: Record<string, unknown>
  embedding: number[] | null
  behavior_summary: Record<string, unknown>
  associated_handles: string[]
  associated_pgp_keys: string[]
  associated_wallets: string[]
  confidence: number
  metadata: Record<string, unknown>
}

export interface InfrastructureIndicator extends BaseEntity {
  indicator_id: string
  type: string
  value: string
  observed_at: string
  source_id: string
  evidence: Record<string, unknown>
  metadata: Record<string, unknown>
}

export type RelationshipType = 
  | 'same_actor'
  | 'same_infrastructure'
  | 'communicates_with'
  | 'financial_link'
  | 'technical_link'
  | 'behavioral_similarity'
  | 'stylometric_similarity'

export type EvidenceClass = 
  | 'identity'
  | 'stylometry'
  | 'behavior'
  | 'infrastructure'
  | 'financial'
  | 'technical'

export interface Relationship extends BaseEntity {
  relationship_id: string
  from_entity_id: string
  to_entity_id: string
  type: RelationshipType
  confidence: number
  evidence_refs: string[]
  evidence_classes: EvidenceClass[]
  source_reliability_summary: Record<string, unknown>
  scoring_version: string
  generated_at: string
  metadata: Record<string, unknown>
}

export type CandidateLinkStatus = 'candidate' | 'accepted' | 'rejected' | 'watch' | 'needs_evidence'
export type ConfidenceBand = 'low' | 'medium' | 'high'

export interface CandidateLink extends BaseEntity {
  candidate_id: string
  case_id: string
  entity_a_id: string
  entity_b_id: string
  status: CandidateLinkStatus
  confidence_band: ConfidenceBand
  score: number
  supporting_evidence: EvidenceItem[]
  contradicting_evidence: EvidenceItem[]
  source_reliability_summary: Record<string, unknown>
  independence_score: number
  scoring_version: string
  generated_at: string
  analyst_notes: string | null
  disposed_at: string | null
  disposed_by: string | null
}

export interface EvidenceItem {
  class: EvidenceClass
  description: string
  source_id: string
  source_reliability: SourceReliability
  weight: number
  details: Record<string, unknown>
}

export type DispositionAction = 'accept' | 'reject' | 'watch' | 'needs_evidence'

export interface AnalystDisposition extends BaseEntity {
  disposition_id: string
  case_id: string
  candidate_link_id: string
  analyst_id: string
  action: DispositionAction
  rationale: string
  evidence_reviewed: string[]
  previous_status: string
  new_status: string
}

export type AuditAction = 'create' | 'update' | 'delete' | 'disposition' | 'ingestion' | 'scoring' | 'export'

export interface AuditLog extends BaseEntity {
  log_id: string
  case_id: string | null
  analyst_id: string | null
  action: AuditAction
  entity_type: string
  entity_id: string
  changes: Record<string, unknown>
  ip_address: string | null
  user_agent: string | null
}

export interface Analyst extends BaseEntity {
  analyst_id: string
  name: string
  email: string
  role: string
  is_active: boolean
}