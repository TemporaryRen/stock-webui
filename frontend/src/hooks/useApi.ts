import { useQuery, useMutation, UseQueryOptions, UseMutationOptions } from '@tanstack/react-query'
import { API_BASE_URL } from '@/lib/api'

/**
 * Generic API fetch function.
 *
 * @param endpoint - API endpoint path (e.g., '/api/v1/health')
 * @param options - Fetch options
 * @returns Promise with parsed JSON response
 */
async function apiFetch<T>(endpoint: string, options?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    headers: {
      'Content-Type': 'application/json',
      ...options?.headers,
    },
    ...options,
  })

  if (!response.ok) {
    const error = await response.json().catch(() => ({ message: 'An error occurred' }))
    throw new Error(error.message || `HTTP ${response.status}`)
  }

  return response.json()
}

/**
 * Hook for GET requests using TanStack Query.
 *
 * @param endpoint - API endpoint path
 * @param options - TanStack Query options
 * @returns Query result
 */
export function useApiQuery<T>(
  endpoint: string,
  options?: Omit<UseQueryOptions<T>, 'queryKey' | 'queryFn'>
) {
  return useQuery<T>({
    queryKey: [endpoint],
    queryFn: () => apiFetch<T>(endpoint),
    ...options,
  })
}

/**
 * Hook for POST/PUT/PATCH/DELETE requests using TanStack Query.
 *
 * @param endpoint - API endpoint path
 * @param method - HTTP method
 * @param options - TanStack Query mutation options
 * @returns Mutation result
 */
export function useApiMutation<TData, TVariables>(
  endpoint: string,
  method: 'POST' | 'PUT' | 'PATCH' | 'DELETE' = 'POST',
  options?: UseMutationOptions<TData, Error, TVariables>
) {
  return useMutation<TData, Error, TVariables>({
    mutationFn: (variables) =>
      apiFetch<TData>(endpoint, {
        method,
        body: JSON.stringify(variables),
      }),
    ...options,
  })
}
