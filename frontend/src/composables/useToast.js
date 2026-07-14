import { reactive } from 'vue'

let seq = 0
const state = reactive({ items: [] })

function push(message, type = 'info', timeout = 2800) {
  const id = ++seq
  state.items.push({ id, message, type })
  setTimeout(() => dismiss(id), timeout)
}

function dismiss(id) {
  const index = state.items.findIndex((t) => t.id === id)
  if (index !== -1) state.items.splice(index, 1)
}

export function useToast() {
  return {
    toasts: state,
    dismiss,
    success: (msg) => push(msg, 'success'),
    error: (msg) => push(msg, 'error'),
    info: (msg) => push(msg, 'info'),
  }
}
