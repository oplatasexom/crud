<script setup>
import { onMounted, ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { recordsApi } from '@/api/client'
import { useAuth } from '@/composables/useAuth'
import { useToast } from '@/composables/useToast'
import RecordModal from '@/components/RecordModal.vue'
import ConfirmModal from '@/components/ConfirmModal.vue'

const router = useRouter()
const toast = useToast()
const { state, logout } = useAuth()

const records = ref([])
const loading = ref(true)
const saving = ref(false)
const deleting = ref(false)

const showRecordModal = ref(false)
const editingRecord = ref(null)
const deletingId = ref(null)
const showConfirm = computed(() => deletingId.value !== null)

const username = computed(() => state.user?.name || 'Пользователь')
const avatarUrl = computed(() =>
  state.user?.avatar
    ? `https://avatars.yandex.net/get-yapic/${state.user.avatar}/islands-68`
    : 'https://avatars.yandex.net/get-yapic/0/0-0/islands-68',
)

async function loadRecords() {
  loading.value = true
  try {
    records.value = await recordsApi.list()
  } catch (error) {
    toast.error(error.message)
    if (error.status === 401) router.replace({ name: 'landing' })
  } finally {
    loading.value = false
  }
}

function openCreate() {
  editingRecord.value = null
  showRecordModal.value = true
}

function openEdit(record) {
  editingRecord.value = record
  showRecordModal.value = true
}

function closeRecordModal() {
  showRecordModal.value = false
  editingRecord.value = null
}

async function saveRecord(payload) {
  saving.value = true
  try {
    if (editingRecord.value) {
      await recordsApi.update(editingRecord.value.id, payload)
      toast.success('Запись обновлена')
    } else {
      await recordsApi.create(payload)
      toast.success('Запись создана')
    }
    closeRecordModal()
    await loadRecords()
  } catch (error) {
    toast.error(error.message)
  } finally {
    saving.value = false
  }
}

async function confirmDelete() {
  deleting.value = true
  try {
    await recordsApi.remove(deletingId.value)
    toast.success('Запись удалена')
    deletingId.value = null
    await loadRecords()
  } catch (error) {
    toast.error(error.message)
  } finally {
    deleting.value = false
  }
}

async function onLogout() {
  try {
    await logout()
  } finally {
    router.replace({ name: 'landing' })
  }
}

onMounted(loadRecords)
</script>

<template>
  <main class="container">
    <header class="app-header">
      <h1>Управление записями</h1>
      <div class="user-chip">
        <img :src="avatarUrl" alt="avatar" />
        <span>{{ username }}</span>
        <button class="btn btn-danger" @click="onLogout">Выйти</button>
      </div>
    </header>

    <div class="toolbar">
      <button class="btn btn-primary" @click="openCreate">Создать запись</button>
    </div>

    <div v-if="loading" class="loading">Загрузка…</div>

    <div v-else class="table-wrap">
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Название</th>
            <th>Статус</th>
            <th>Дата создания</th>
            <th>Действия</th>
          </tr>
        </thead>
        <tbody>
          <tr v-if="records.length === 0">
            <td colspan="5" class="empty-state">Записей пока нет. Создайте первую!</td>
          </tr>
          <tr v-for="row in records" :key="row.id">
            <td>{{ row.id }}</td>
            <td>{{ row.title }}</td>
            <td>
              <span
                class="badge"
                :class="row.status === 'Неактивен' ? 'badge-inactive' : 'badge-active'"
              >
                {{ row.status }}
              </span>
            </td>
            <td>{{ row.created_at }}</td>
            <td>
              <button class="action-btn" title="Редактировать" @click="openEdit(row)">✏️</button>
              <button class="action-btn" title="Удалить" @click="deletingId = row.id">🗑️</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <RecordModal
      v-if="showRecordModal"
      :record="editingRecord"
      :busy="saving"
      @save="saveRecord"
      @cancel="closeRecordModal"
    />

    <ConfirmModal
      v-if="showConfirm"
      title="Вы уверены, что хотите удалить запись?"
      :busy="deleting"
      @confirm="confirmDelete"
      @cancel="deletingId = null"
    />
  </main>
</template>
