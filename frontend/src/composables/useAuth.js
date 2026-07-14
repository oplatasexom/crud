import { reactive, readonly } from 'vue'
import { authApi } from '@/api/client'

// Глобальное состояние сессии, разделяемое между компонентами и роутером.
const state = reactive({
  authenticated: false,
  user: null,
  loaded: false,
})

async function fetchSession() {
  try {
    const data = await authApi.session()
    state.authenticated = Boolean(data.authenticated)
    state.user = data.user || null
  } catch {
    state.authenticated = false
    state.user = null
  } finally {
    state.loaded = true
  }
  return state.authenticated
}

async function logout() {
  await authApi.logout()
  state.authenticated = false
  state.user = null
}

export function useAuth() {
  return {
    state: readonly(state),
    fetchSession,
    logout,
  }
}
