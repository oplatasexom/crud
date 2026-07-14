// Тонкая обёртка над fetch: единый разбор ошибок и передача cookie сессии.
export async function api(url, options = {}) {
  const response = await fetch(url, {
    credentials: 'include',
    headers: {
      'Content-Type': 'application/json',
      ...(options.headers || {}),
    },
    ...options,
  })

  if (!response.ok) {
    let detail = 'Ошибка сети'
    try {
      const body = await response.json()
      detail = body.detail || detail
    } catch {
      detail = `HTTP ${response.status}`
    }
    const error = new Error(detail)
    error.status = response.status
    throw error
  }

  if (response.status === 204) return null
  return response.json()
}

// --- Ресурсы приложения --------------------------------------------------
export const recordsApi = {
  list: () => api('/api/records'),
  create: (payload) => api('/api/records', { method: 'POST', body: JSON.stringify(payload) }),
  update: (id, payload) =>
    api(`/api/records/${id}`, { method: 'PUT', body: JSON.stringify(payload) }),
  remove: (id) => api(`/api/records/${id}`, { method: 'DELETE' }),
}

export const authApi = {
  session: () => api('/auth/session'),
  logout: () => api('/auth/logout', { method: 'POST' }),
}
