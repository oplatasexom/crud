<script setup>
import { reactive, computed } from 'vue'

const props = defineProps({
  record: { type: Object, default: null },
  busy: { type: Boolean, default: false },
})
const emit = defineEmits(['save', 'cancel'])

const isEdit = computed(() => Boolean(props.record))

const form = reactive({
  title: props.record?.title ?? '',
  description: props.record?.description ?? '',
  active: props.record ? props.record.status !== 'Неактивен' : true,
})

function submit() {
  const payload = {
    title: form.title.trim(),
    description: form.description.trim(),
    active: form.active,
  }
  if (!payload.title) return
  emit('save', payload)
}
</script>

<template>
  <div class="modal-backdrop" @click.self="emit('cancel')">
    <div class="modal">
      <h3>{{ isEdit ? 'Редактировать запись' : 'Создать запись' }}</h3>

      <div class="field">
        <label for="title">Название</label>
        <input id="title" v-model="form.title" maxlength="120" @keyup.enter="submit" />
      </div>

      <div class="field">
        <label for="description">Описание</label>
        <textarea id="description" v-model="form.description" rows="4" maxlength="1000"></textarea>
      </div>

      <div class="field">
        <label for="active">Статус</label>
        <select id="active" v-model="form.active">
          <option :value="true">Активен</option>
          <option :value="false">Неактивен</option>
        </select>
      </div>

      <div class="modal-actions">
        <button class="btn" :disabled="busy" @click="emit('cancel')">Отмена</button>
        <button class="btn btn-primary" :disabled="busy || !form.title.trim()" @click="submit">
          {{ busy ? 'Сохранение…' : 'Сохранить' }}
        </button>
      </div>
    </div>
  </div>
</template>
