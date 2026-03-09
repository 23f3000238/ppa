<template>
  <div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h3 class="fw-bold mb-0"><i class="bi bi-briefcase me-2 text-primary"></i>My Placement Drives</h3>
      <router-link to="/company/drives/new" class="btn btn-primary">
        <i class="bi bi-plus me-2"></i>Create Drive
      </router-link>
    </div>
    <div v-if="loading" class="text-center py-5"><div class="spinner-border text-primary"></div></div>
    <div v-else class="row g-3">
      <div v-for="d in drives" :key="d.id" class="col-md-6">
        <div class="card h-100 p-3">
          <div class="d-flex justify-content-between">
            <h6 class="fw-bold">{{ d.title }}</h6>
            <span :class="`badge ${ d.status==='approved'?'bg-success': d.status==='pending'?'bg-warning text-dark': d.status==='closed'?'bg-secondary':'bg-danger' }`">{{ d.status }}</span>
          </div>
          <p class="text-muted small mb-2">{{ d.job_type }} · {{ d.location || 'Remote' }}</p>
          <div class="d-flex gap-3 text-muted small mb-3">
            <span><i class="bi bi-people me-1"></i>{{ d.application_count }} apps</span>
            <span><i class="bi bi-star me-1"></i>Min CGPA: {{ d.min_cgpa }}</span>
            <span><i class="bi bi-calendar me-1"></i>{{ new Date(d.application_deadline).toLocaleDateString() }}</span>
          </div>
          <div class="mt-auto d-flex gap-2">
            <router-link :to="`/company/drives/${d.id}`" class="btn btn-outline-primary btn-sm">
              <i class="bi bi-people me-1"></i>Applicants
            </router-link>
            <button v-if="d.status==='approved'" class="btn btn-outline-warning btn-sm" @click="closeDrive(d.id)">Close</button>
          </div>
        </div>
      </div>
      <div v-if="!drives.length" class="col-12 text-center py-5 text-muted">
        <i class="bi bi-briefcase" style="font-size:3rem;opacity:.3"></i>
        <p class="mt-2">No drives created yet. <router-link to="/company/drives/new">Create your first drive!</router-link></p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../../utils/api'

const drives = ref([])
const loading = ref(false)

async function fetchDrives() {
  loading.value = true
  try { const res = await api.get('/company/drives'); drives.value = res.data.drives }
  catch(e) { console.error(e) }
  finally { loading.value = false }
}

async function closeDrive(id) {
  if (!confirm('Close this drive?')) return
  try { await api.put(`/company/drives/${id}/close`); await fetchDrives() }
  catch(e) { alert('Failed to close drive') }
}
onMounted(fetchDrives)
</script>
