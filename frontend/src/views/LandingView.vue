<script setup>
import { onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuth } from '@/composables/useAuth'

const router = useRouter()
const { state, fetchSession } = useAuth()

onMounted(async () => {
  if (!state.loaded) await fetchSession()
  // Уже авторизован — сразу в панель.
  if (state.authenticated) router.replace({ name: 'dashboard' })
})
</script>

<template>
  <header class="topbar">
    <div class="brand">CRUD Project</div>
    <nav class="nav">
      <RouterLink to="/">Главная</RouterLink>
      <a href="#">О нас</a>
      <a href="#">Помощь</a>
    </nav>
    <button class="btn btn-primary" @click="router.push('/login')">Войти</button>
  </header>

  <main class="container">
    <section class="hero">
      <h1>Управляйте данными легко и безопасно</h1>
      <p>Авторизуйтесь через Яндекс, чтобы начать работу с панелью управления</p>
      <button class="btn btn-yandex" @click="router.push('/login')">
        Войти через Яндекс ID
      </button>
    </section>
  </main>
</template>
