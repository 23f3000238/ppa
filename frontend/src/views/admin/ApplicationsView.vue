<template>
  <div class="container py-4">
    <h3 class="fw-bold mb-4"><i class="bi bi-file-earmark-text me-2 text-primary"></i>All Applications</h3>
    <div class="card mb-3 p-3">
      <select v-model="statusFilter" class="form-select" style="max-width:200px" @change="fetchApps">
        <option value="">All Status</option>
        <option value="applied">Applied</option>
        <option value="shortlisted">Shortlisted</option>
        <option value="interview_scheduled">Interview Scheduled</option>
        <option value="selected">Selected</option>
        <option value="rejected">Rejected</option>
      </select>
    </div>
    <div v-if="loading" class="text-center py-5"><div class="spinner-border text-primary"></div></div>
    <div v-else class="card">
      <div class="table-responsive">
        <table class="table table-hover mb-0">
          <thead class="table-light">
            <tr><th>Student</th><th>Drive / Company</th><th>Status</th><th>Applied</th><th>Interview</th></tr>
          </thead>
          <tbody>
            <tr v-for="a in apps" :key="a.id">
              <td><div class="fw-medium">{{ a.student_name }}</div><small class="text-muted">{{ a.student_roll }} | CGPA: {{ a.student_cgpa }}</small></td>
              <td><div>{{ a.drive_title }}</div><small class="text-muted">{{ a.company_name }}</small></td>
              <td><span :class="appBadge(a.status)">{{ a.status.replace('_',' ') }}</span></td>
              <td><small>{{ new Date(a.applied_at).toLocaleDateString() }}</small></td>
              <td><small>{{ a.interview_date ? new Date(a.interview_date).toLocaleString() : '-' }}</small></td>
            </tr>
            <tr v-if="!apps.length"><td colspan="5" class="text-center py-4 text-muted">No applications found</td></tr>
          </tbody>
        </table>
      </div>
      <div class="p-2 text-muted small border-top">Total: {{ total }} applications</div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../../utils/api'

const apps = ref([])
const loading = ref(false)
const statusFilter = ref('')
const total = ref(0)

const appBadge = s => `badge ${ s==='applied'?'bg-primary': s==='shortlisted'?'bg-info': s==='interview_scheduled'?'bg-warning text-dark': s==='selected'?'bg-success': 'bg-danger' }`

async function fetchApps() {
  loading.value = true
  try {
    const res = await api.get('/admin/applications', { params: { status: statusFilter.value, per_page: 100 } })
    apps.value = res.data.applications
    total.value = res.data.total
  } catch(e) { console.error(e) }
  finally { loading.value = false }
}
onMounted(fetchApps)
</script>
