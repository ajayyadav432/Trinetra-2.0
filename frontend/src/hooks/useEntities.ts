import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { api } from '../utils/api'
import type { 
  Handle, HandleCreate, 
  PGPKey, PGPKeyCreate,
  Wallet, WalletCreate,
  Post, PostCreate,
  Persona, PersonaCreate,
  InfrastructureIndicator, InfrastructureIndicatorCreate
} from '../types'

const ENTITIES_KEY = 'entities'

// Handles
export function useHandles(page = 1, pageSize = 20) {
  return useQuery({
    queryKey: [ENTITIES_KEY, 'handles', page, pageSize],
    queryFn: async () => {
      const { data } = await api.get<Handle[]>(`/entities/handles?page=${page}&page_size=${pageSize}`)
      return data
    },
  })
}

export function useHandle(id: string) {
  return useQuery({
    queryKey: [ENTITIES_KEY, 'handles', id],
    queryFn: async () => {
      const { data } = await api.get<Handle>(`/entities/handles/${id}`)
      return data
    },
    enabled: !!id,
  })
}

export function useCreateHandle() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: async (handleData: HandleCreate) => {
      const { data } = await api.post<Handle>('/entities/handles', handleData)
      return data
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: [ENTITIES_KEY, 'handles'] })
    },
  })
}

// PGP Keys
export function usePGPKeys(page = 1, pageSize = 20) {
  return useQuery({
    queryKey: [ENTITIES_KEY, 'pgp-keys', page, pageSize],
    queryFn: async () => {
      const { data } = await api.get<PGPKey[]>(`/entities/pgp-keys?page=${page}&page_size=${pageSize}`)
      return data
    },
  })
}

export function usePGPKey(id: string) {
  return useQuery({
    queryKey: [ENTITIES_KEY, 'pgp-keys', id],
    queryFn: async () => {
      const { data } = await api.get<PGPKey>(`/entities/pgp-keys/${id}`)
      return data
    },
    enabled: !!id,
  })
}

export function useCreatePGPKey() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: async (keyData: PGPKeyCreate) => {
      const { data } = await api.post<PGPKey>('/entities/pgp-keys', keyData)
      return data
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: [ENTITIES_KEY, 'pgp-keys'] })
    },
  })
}

// Wallets
export function useWallets(page = 1, pageSize = 20, chain?: string) {
  return useQuery({
    queryKey: [ENTITIES_KEY, 'wallets', page, pageSize, chain],
    queryFn: async () => {
      const params = new URLSearchParams({ page: page.toString(), page_size: pageSize.toString() })
      if (chain) params.append('chain', chain)
      const { data } = await api.get<Wallet[]>(`/entities/wallets?${params}`)
      return data
    },
  })
}

export function useWallet(id: string) {
  return useQuery({
    queryKey: [ENTITIES_KEY, 'wallets', id],
    queryFn: async () => {
      const { data } = await api.get<Wallet>(`/entities/wallets/${id}`)
      return data
    },
    enabled: !!id,
  })
}

export function useCreateWallet() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: async (walletData: WalletCreate) => {
      const { data } = await api.post<Wallet>('/entities/wallets', walletData)
      return data
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: [ENTITIES_KEY, 'wallets'] })
    },
  })
}

// Posts
export function usePosts(page = 1, pageSize = 20, authorHandle?: string, sourceId?: string) {
  return useQuery({
    queryKey: [ENTITIES_KEY, 'posts', page, pageSize, authorHandle, sourceId],
    queryFn: async () => {
      const params = new URLSearchParams({ page: page.toString(), page_size: pageSize.toString() })
      if (authorHandle) params.append('author_handle', authorHandle)
      if (sourceId) params.append('source_id', sourceId)
      const { data } = await api.get<Post[]>(`/entities/posts?${params}`)
      return data
    },
  })
}

export function usePost(id: string) {
  return useQuery({
    queryKey: [ENTITIES_KEY, 'posts', id],
    queryFn: async () => {
      const { data } = await api.get<Post>(`/entities/posts/${id}`)
      return data
    },
    enabled: !!id,
  })
}

export function useCreatePost() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: async (postData: PostCreate) => {
      const { data } = await api.post<Post>('/entities/posts', postData)
      return data
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: [ENTITIES_KEY, 'posts'] })
    },
  })
}

// Personas
export function usePersonas(page = 1, pageSize = 20) {
  return useQuery({
    queryKey: [ENTITIES_KEY, 'personas', page, pageSize],
    queryFn: async () => {
      const { data } = await api.get<Persona[]>(`/entities/personas?page=${page}&page_size=${pageSize}`)
      return data
    },
  })
}

export function usePersona(id: string) {
  return useQuery({
    queryKey: [ENTITIES_KEY, 'personas', id],
    queryFn: async () => {
      const { data } = await api.get<Persona>(`/entities/personas/${id}`)
      return data
    },
    enabled: !!id,
  })
}

export function useCreatePersona() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: async (personaData: PersonaCreate) => {
      const { data } = await api.post<Persona>('/entities/personas', personaData)
      return data
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: [ENTITIES_KEY, 'personas'] })
    },
  })
}

// Infrastructure
export function useInfrastructure(page = 1, pageSize = 20, type?: string) {
  return useQuery({
    queryKey: [ENTITIES_KEY, 'infrastructure', page, pageSize, type],
    queryFn: async () => {
      const params = new URLSearchParams({ page: page.toString(), page_size: pageSize.toString() })
      if (type) params.append('type', type)
      const { data } = await api.get<InfrastructureIndicator[]>(`/entities/infrastructure?${params}`)
      return data
    },
  })
}

export function useInfrastructureItem(id: string) {
  return useQuery({
    queryKey: [ENTITIES_KEY, 'infrastructure', id],
    queryFn: async () => {
      const { data } = await api.get<InfrastructureIndicator>(`/entities/infrastructure/${id}`)
      return data
    },
    enabled: !!id,
  })
}

export function useCreateInfrastructure() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: async (indData: InfrastructureIndicatorCreate) => {
      const { data } = await api.post<InfrastructureIndicator>('/entities/infrastructure', indData)
      return data
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: [ENTITIES_KEY, 'infrastructure'] })
    },
  })
}