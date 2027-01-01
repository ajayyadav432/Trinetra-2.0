import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { api, type PaginatedResponse } from '../utils/api'
import type { CandidateLink, CandidateLinkCreate, CandidateLinkUpdate, CandidateLinkStatus, ConfidenceBand } from '../types'

const CANDIDATE_LINKS_KEY = 'candidateLinks'

export function useCandidateLinks(
  page = 1,
  pageSize = 20,
  caseId?: string,
  status?: CandidateLinkStatus,
  confidenceBand?: ConfidenceBand
) {
  return useQuery({
    queryKey: [CANDIDATE_LINKS_KEY, page, pageSize, caseId, status, confidenceBand],
    queryFn: async () => {
      const params = new URLSearchParams({
        page: page.toString(),
        page_size: pageSize.toString(),
      })
      if (caseId) params.append('case_id', caseId)
      if (status) params.append('status', status)
      if (confidenceBand) params.append('confidence_band', confidenceBand)
      const { data } = await api.get<PaginatedResponse<CandidateLink>>(`/candidate-links?${params}`)
      return data
    },
  })
}

export function useCandidateLink(id: string) {
  return useQuery({
    queryKey: [CANDIDATE_LINKS_KEY, id],
    queryFn: async () => {
      const { data } = await api.get<CandidateLink>(`/candidate-links/${id}`)
      return data
    },
    enabled: !!id,
  })
}

export function useCreateCandidateLink() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: async (linkData: CandidateLinkCreate) => {
      const { data } = await api.post<CandidateLink>('/candidate-links', linkData)
      return data
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: [CANDIDATE_LINKS_KEY] })
    },
  })
}

export function useUpdateCandidateLink() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: async ({ id, ...linkData }: CandidateLinkUpdate & { id: string }) => {
      const { data } = await api.patch<CandidateLink>(`/candidate-links/${id}`, linkData)
      return data
    },
    onSuccess: (_, variables) => {
      queryClient.invalidateQueries({ queryKey: [CANDIDATE_LINKS_KEY] })
      queryClient.invalidateQueries({ queryKey: [CANDIDATE_LINKS_KEY, variables.id] })
    },
  })
}

export function useDeleteCandidateLink() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: async (id: string) => {
      await api.delete(`/candidate-links/${id}`)
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: [CANDIDATE_LINKS_KEY] })
    },
  })
}