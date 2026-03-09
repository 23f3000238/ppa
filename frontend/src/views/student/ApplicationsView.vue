<template>
  <div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h3 class="fw-bold mb-0"><i class="bi bi-file-text me-2 text-primary"></i>My Applications</h3>
      <div class="d-flex gap-2">
        <a :href="exportUrl" class="btn btn-outline-success btn-sm" download>
          <i class="bi bi-download me-1"></i>Export CSV
        </a>
        <button class="btn btn-outline-primary btn-sm" @click="triggerAsyncExport">
          <i class="bi bi-envelope me-1"></i>Email CSV
        </button>
      </div>
    </div>

    <div v-if="asyncMsg" class="alert alert-info">{{ asyncMsg }}</div>

    <div class="row g-2 mb-4">
      <div v-for="(count, status) in statusCounts" :key="status"
           class="col" style="cursor:pointer"
           @click="activeStatus = activeStatus === status ? '' : status">
        <div class="card text-center p-2" :class="activeStatus === status ? 'border-primary' : ''">
          <div class="fw-bold" :class="statusColor(status)">{{ count }}</div>
          <small class="text-muted text-capitalize">{{ status.replace('_',' ') }}</small>
        </div>
      </div>
    </div>

    <div v-if="loading" class="text-center py-5"><div class="spinner-border text-primary"></div></div>
    <div v-else class="card">
      <div class="table-responsive">
        <table class="table table-hover mb-0">
          <thead class="table-light">
            <tr><th>Company</th><th>Drive</th><th>Status</th><th>Applied</th><th>Interview</th><th>Offer</th></tr>
          </thead>
          <tbody>
            <tr v-for="a in filteredApps" :key="a.id">
              <td class="fw-medium">{{ a.company_name }}</td>
              <td>{{ a.drive_title }}</td>
              <td><span :class="appBadge(a.status)">{{ a.status.replace('_',' ') }}</span></td>
              <td><small>{{ new Date(a.applied_at).toLocaleDateString() }}</small></td>
              <td><small>{{ a.interview_date ? new Date(a.interview_date).toLocaleString() : '-' }}</small></td>
              <td><small>{{ a.offer_salary ? `₹${a.offer_salary} LPA` : '-' }}</small></td>
            </tr>
            <tr v-if="!filteredApps.length"><td colspan="6" class="text-center py-4 text-muted">No applications found</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import api from '../../utils/api'

const apps = ref([])
const loading = ref(false)
const activeStatus = ref('')
const asyncMsg = ref('')
const exportUrl = '/api/student/applications/export/sync'

const appBadge = s => `badge ${ s==='applied'?'bg-primary': s==='shortlisted'?'bg-info': s==='interview_scheduled'?'bg-warning text-dark': s==='selected'?'bg-success':'bg-danger' }`
const statusColor = s => ({ 'text-primary': s==='applied', 'text-info': s==='shortlisted', 'text-warning': s==='interview_scheduled', 'text-success': s==='selected', 'text-danger': s==='rejected' })

const statusCounts = computed(() => {
  const c = {}
  apps.value.forEach(a => { c[a.status] = (c[a.status] || 0) + 1 })
  return c
})

const filteredApps = computed(() => activeStatus.value ? apps.value.filter(a => a.status === activeStatus.value) : apps.value)

async function fetchApps() {
  loading.value = true
  try { const res = await api.get('/student/applications'); apps.value = res.data.applications }
  catch(e) { console.error(e) }
  finally { loading.value = false }
}

async function triggerAsyncExport() {
  try {
    await api.get('/student/applications/export')
    asyncMsg.value = 'Export triggered! You will receive an email with the CSV shortly.'
    setTimeout(() => asyncMsg.value = '', 5000)
  } catch(e) { asyncMsg.value = 'Export failed. Please try direct download.' }
}
onMounted(fetchApps)
</script>
