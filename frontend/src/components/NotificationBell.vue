<template>
  <div class="position-relative">
    <button class="btn btn-sm btn-light position-relative" @click="toggleDropdown" ref="bellBtn">
      <i class="bi bi-bell fs-5"></i>
      <span v-if="unreadCount" class="notif-dot"></span>
    </button>

    <div v-if="open" class="position-absolute end-0 mt-1 bg-white shadow-lg rounded-3 border" style="width:340px;z-index:1000;top:100%">
      <div class="d-flex align-items-center justify-content-between px-3 py-2 border-bottom">
        <span class="fw-semibold">Notifications</span>
        <button v-if="unreadCount" class="btn btn-link btn-sm p-0 text-primary" @click="markAllRead">Mark all read</button>
      </div>
      <div style="max-height:320px;overflow-y:auto">
        <div v-if="!notifications.length" class="text-center text-muted py-4" style="font-size:0.9rem">
          <i class="bi bi-bell-slash d-block fs-2 mb-1"></i>No notifications
        </div>
        <div v-for="n in notifications" :key="n.id"
          class="px-3 py-2 border-bottom notif-item"
          :class="{ 'bg-light': !n.is_read }"
          @click="markRead(n)">
          <div class="d-flex align-items-start gap-2">
            <div class="rounded-circle bg-primary bg-opacity-10 d-flex align-items-center justify-content-center mt-1" style="width:30px;height:30px;min-width:30px">
              <i class="bi bi-bell-fill text-primary" style="font-size:0.7rem"></i>
            </div>
            <div class="flex-grow-1">
              <div class="fw-semibold" style="font-size:0.85rem">{{ n.title }}</div>
              <div class="text-muted" style="font-size:0.78rem">{{ n.message }}</div>
              <div class="text-muted" style="font-size:0.72rem">{{ formatTime(n.created_at) }}</div>
            </div>
            <div v-if="!n.is_read" class="bg-primary rounded-circle" style="width:8px;height:8px;min-width:8px;margin-top:6px"></div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import api from '@/utils/api'

const notifications = ref([])
const open = ref(false)
const bellBtn = ref(null)

const unreadCount = computed(() => notifications.value.filter(n => !n.is_read).length)

async function fetchNotifications() {
  try {
    const res = await api.get('/student/notifications')
    notifications.value = res.data.notifications
  } catch {}
}

function toggleDropdown() { open.value = !open.value }

async function markRead(notif) {
  if (notif.is_read) return
  try {
    await api.put(`/student/notifications/${notif.id}/read`)
    notif.is_read = true
  } catch {}
}

async function markAllRead() {
  try {
    await api.put('/student/notifications/read-all')
    notifications.value.forEach(n => n.is_read = true)
  } catch {}
}

function formatTime(dt) {
  if (!dt) return ''
  const d = new Date(dt)
  const now = new Date()
  const diff = (now - d) / 1000
  if (diff < 60) return 'Just now'
  if (diff < 3600) return `${Math.floor(diff / 60)}m ago`
  if (diff < 86400) return `${Math.floor(diff / 3600)}h ago`
  return d.toLocaleDateString()
}

function handleClickOutside(e) {
  if (bellBtn.value && !bellBtn.value.contains(e.target)) {
    open.value = false
  }
}

onMounted(() => {
  fetchNotifications()
  document.addEventListener('click', handleClickOutside)
  // Poll every 30s
  const interval = setInterval(fetchNotifications, 30000)
  onUnmounted(() => {
    clearInterval(interval)
    document.removeEventListener('click', handleClickOutside)
  })
})
</script>

<style scoped>
.notif-item { cursor: pointer; transition: background 0.15s; }
.notif-item:hover { background: #f0f4ff !important; }
</style>
