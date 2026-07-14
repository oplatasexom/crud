import { createRouter, createWebHistory } from 'vue-router'
import { useAuth } from '@/composables/useAuth'

const routes = [
  {
    path: '/',
    name: 'landing',
    component: () => import('@/views/LandingView.vue'),
  },
  {
    path: '/login',
    name: 'login',
    component: () => import('@/views/LoginView.vue'),
  },
  {
    path: '/dashboard',
    name: 'dashboard',
    component: () => import('@/views/DashboardView.vue'),
    meta: { requiresAuth: true },
  },
  { path: '/:pathMatch(.*)*', redirect: '/' },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

// Гвард маршрутов: защищённые страницы требуют активной сессии.
router.beforeEach(async (to) => {
  const { state, fetchSession } = useAuth()

  if (!state.loaded) {
    await fetchSession()
  }

  if (to.meta.requiresAuth && !state.authenticated) {
    return { name: 'landing' }
  }
  return true
})

export default router
