<template>
  <div class="container py-4">
    <h3 class="fw-bold mb-4"><i class="bi bi-briefcase me-2 text-primary"></i>Manage Placement Drives</h3>
    <div class="card mb-3 p-3">
      <select v-model="statusFilter" class="form-select" style="max-width:200px" @change="fetchDrives">
        <option value="">All Status</option>
        <option value="pending">Pending</option>
        <option value="approved">Approved</option>
        <option value="rejected">Rejected</option>
        <option value="closed">Closed</option>
      </select>
    </div>
    <div v-if="loading" class="text-center py-5"><div class="spinner-border text-primary"></div></div>
    <div v-else class="row g-3">
      <div v-for="d in drives" :key="d.id" class="col-md-6">
        <div class="card h-100 p-3">
          <div class="d-flex justify-content-between align-items-start">
            <div>
              <h6 class="fw-bold mb-1">{{ d.title }}</h6>
              <p class="text-muted small mb-1"><i class="bi bi-building me-1"></i>{{ d.company_name }}</p>
              <p class="text-muted small mb-2"><i class="bi bi-geo-alt me-1"></i>{{ d.location || 'N/A' }}</p>
            </div>
            <span :class="driveBadge(d.status)">{{ d.status }}</span>
          </div>
          <div class="row g-1 text-center border-top pt-2 mt-2">
            <div class="col-4"><small class="text-muted d-block">Type</small><strong class="small">{{ d.job_type }}</strong></div>
            <div class="col-4"><small class="text-muted d-block">Min CGPA</small><strong class="small">{{ d.min_cgpa }}</strong></div>
            <div class="col-4"><small class="text-muted d-block">Apps</small><strong class="small">{{ d.application_count }}</strong></div>
          </div>
          <div class="d-flex gap-1 mt-2">
            <button v-if="d.status==='pending'" class="btn btn-success btn-sm flex-fill" @click="action(d.id,'approve')">Approve</button>
            <button v-if="d.status==='pending'" class="btn btn-danger btn-sm flex-fill" @click="action(d.id,'reject')">Reject</button>
            <button v-if="d.status==='approved'" class="btn btn-warning btn-sm flex-fill" @click="action(d.id,'close')">Close</button>
            <small v-if="d.status!=='pending'" class="text-muted align-self-center ms-auto">
              Deadline: {{ new Date(d.application_deadline).toLocaleDateString() }}
            </small>
          </div>
        </div>
      </div>
      <div v-if="!drives.length" class="col-12 text-center py-5 text-muted">No drives found</div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../../utils/api'

const drives = ref([])
const loading = ref(false)
const statusFilter = ref('')

const driveBadge = s => `badge ${ s==='pending'?'bg-warning text-dark': s==='approved'?'bg-success': s==='rejected'?'bg-danger':'bg-secondary' }`

async function fetchDrives() {
  loading.value = true
  try {
    const res = await api.get('/admin/drives', { params: { status: statusFilter.value, per_page: 100 } })
    drives.value = res.data.drives
  } catch(e) { console.error(e) }
  finally { loading.value = false }
}

async function action(id, type) {
  try { await api.put(`/admin/drives/${id}/${type}`); await fetchDrives() }
  catch(e) { alert(e.response?.data?.message || 'Action failed') }
}
onMounted(fetchDrives)
</script>
