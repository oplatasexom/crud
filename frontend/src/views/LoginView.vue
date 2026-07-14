<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useToast } from '@/composables/useToast'

const router = useRouter()
const toast = useToast()
const consent = ref(false)

function continueWithYandex() {
  if (!consent.value) {
    toast.error('Нужно дать согласие на обработку персональных данных.')
    return
  }
  // Полная навигация: backend редиректит на страницу авторизации Яндекса.
  window.location.href = '/auth/login'
}
</script>

<template>
  <main class="container">
    <section class="auth-card">
      <h1>Подтверждение личности</h1>
      <p class="auth-note">
        Вы будете перенаправлены на серверы Яндекса. Мы не храним ваши пароли.
      </p>

      <div class="checkbox-row">
        <input id="consent" v-model="consent" type="checkbox" />
        <label for="consent">Согласие на обработку персональных данных</label>
      </div>

      <div class="auth-actions">
        <button class="btn btn-yandex" @click="continueWithYandex">Продолжить с Яндексом</button>
        <button class="btn" @click="router.push('/')">Назад</button>
      </div>
    </section>
  </main>
</template>
