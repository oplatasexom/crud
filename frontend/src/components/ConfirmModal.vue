<script setup>
defineProps({
  title: { type: String, default: 'Вы уверены?' },
  busy: { type: Boolean, default: false },
})
const emit = defineEmits(['confirm', 'cancel'])
</script>

<template>
  <div class="modal-backdrop" @click.self="emit('cancel')">
    <div class="modal">
      <h3>{{ title }}</h3>
      <div class="modal-actions">
        <button class="btn" :disabled="busy" @click="emit('cancel')">Отмена</button>
        <button class="btn btn-danger" :disabled="busy" @click="emit('confirm')">
          {{ busy ? 'Удаление…' : 'Подтвердить' }}
        </button>
      </div>
    </div>
  </div>
</template>
