import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { api, type PaginatedResponse } from '../utils/api'
import type { Source, SourceCreate, SourceUpdate, SourceType, SourceReliability } from '../types'

const SOURCES_KEY = 'sources'

export function useSources(page = 1, pageSize = 20, type?: SourceType, isActive?: boolean) {
  return useQuery({
    queryKey: [SOURCES_KEY, page, pageSize, type, isActive],
    queryFn: async () => {
      const params = new URLSearchParams({
        page: page.toString(),
        page_size: pageSize.toString(),
      })
      if (type) params.append('type', type)
      if (isActive !== undefined) params.append('is_active', isActive.toString())
      const { data } = await api.get<PaginatedResponse<Source>>(`/sources?${params}`)
      return data
    },
  })
}

export function useSource(id: string) {
  return useQuery({
    queryKey: [SOURCES_KEY, id],
    queryFn: async () => {
      const { data } = await api.get<Source>(`/sources/${id}`)
      return data
    },
    enabled: !!id,
  })
}

export function useCreateSource() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: async (sourceData: SourceCreate) => {
      const { data } = await api.post<Source>('/sources', sourceData)
      return data
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: [SOURCES_KEY] })
    },
  })
}

export function useUpdateSource() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: async ({ id, ...sourceData }: SourceUpdate & { id: string }) => {
      const { data } = await api.patch<Source>(`/sources/${id}`, sourceData)
      return data
    },
    onSuccess: (_, variables) => {
      queryClient.invalidateQueries({ queryKey: [SOURCES_KEY] })
      queryClient.invalidateQueries({ queryKey: [SOURCES_KEY, variables.id] })
    },
  })
}