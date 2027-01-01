import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { api, type PaginatedResponse } from '../utils/api'
import type { Case, CaseCreate, CaseUpdate, CaseStatus } from '../types'

const CASES_KEY = 'cases'

export function useCases(page = 1, pageSize = 20, status?: CaseStatus) {
  return useQuery({
    queryKey: [CASES_KEY, page, pageSize, status],
    queryFn: async () => {
      const params = new URLSearchParams({
        page: page.toString(),
        page_size: pageSize.toString(),
      })
      if (status) params.append('status', status)
      const { data } = await api.get<PaginatedResponse<Case>>(`/cases?${params}`)
      return data
    },
  })
}

export function useCase(id: string) {
  return useQuery({
    queryKey: [CASES_KEY, id],
    queryFn: async () => {
      const { data } = await api.get<Case>(`/cases/${id}`)
      return data
    },
    enabled: !!id,
  })
}

export function useCreateCase() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: async (caseData: CaseCreate) => {
      const { data } = await api.post<Case>('/cases', caseData)
      return data
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: [CASES_KEY] })
    },
  })
}

export function useUpdateCase() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: async ({ id, ...caseData }: CaseUpdate & { id: string }) => {
      const { data } = await api.patch<Case>(`/cases/${id}`, caseData)
      return data
    },
    onSuccess: (_, variables) => {
      queryClient.invalidateQueries({ queryKey: [CASES_KEY] })
      queryClient.invalidateQueries({ queryKey: [CASES_KEY, variables.id] })
    },
  })
}

export function useDeleteCase() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: async (id: string) => {
      await api.delete(`/cases/${id}`)
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: [CASES_KEY] })
    },
  })
}