import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { api, type PaginatedResponse } from '../utils/api'
import type { Observation, ObservationCreate, ObservationUpdate, ObservationStatus } from '../types'

const OBSERVATIONS_KEY = 'observations'

export function useObservations(
  page = 1,
  pageSize = 20,
  caseId?: string,
  sourceId?: string,
  status?: ObservationStatus
) {
  return useQuery({
    queryKey: [OBSERVATIONS_KEY, page, pageSize, caseId, sourceId, status],
    queryFn: async () => {
      const params = new URLSearchParams({
        page: page.toString(),
        page_size: pageSize.toString(),
      })
      if (caseId) params.append('case_id', caseId)
      if (sourceId) params.append('source_id', sourceId)
      if (status) params.append('status', status)
      const { data } = await api.get<PaginatedResponse<Observation>>(`/observations?${params}`)
      return data
    },
  })
}

export function useObservation(id: string) {
  return useQuery({
    queryKey: [OBSERVATIONS_KEY, id],
    queryFn: async () => {
      const { data } = await api.get<Observation>(`/observations/${id}`)
      return data
    },
    enabled: !!id,
  })
}

export function useCreateObservation() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: async (obsData: ObservationCreate) => {
      const { data } = await api.post<Observation>('/observations', obsData)
      return data
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: [OBSERVATIONS_KEY] })
    },
  })
}