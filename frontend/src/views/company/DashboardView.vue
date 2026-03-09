<template>
  <div class="container py-4">
    <div class="d-flex align-items-center justify-content-between mb-4">
      <div>
        <h3 class="fw-bold mb-0"><i class="bi bi-building me-2 text-primary"></i>{{ dash.company?.name }}</h3>
        <p class="text-muted small mb-0">{{ dash.company?.industry }} · {{ dash.company?.location }}</p>
      </div>
      <router-link to="/company/drives/new" class="btn btn-primary">
        <i class="bi bi-plus-circle me-2"></i>Post New Drive
      </router-link>
    </div>

    <div class="row g-4 mb-4">
      <div class="col-md-3"><div class="card text-center p-3" style="border-left:4px solid #0d6efd">
        <h2 class="fw-bold text-primary">{{ dash.total_drives }}</h2>
        <p class="text-muted mb-0">Total Drives</p>
      </div></div>
      <div class="col-md-3"><div class="card text-center p-3" style="border-left:4px solid #6f42c1">
        <h2 class="fw-bold text-purple">{{ dash.total_applications }}</h2>
        <p class="text-muted mb-0">Total Applications</p>
      </div></div>
      <div class="col-md-3"><div class="card text-center p-3" style="border-left:4px solid #ffc107">
        <h2 class="fw-bold text-warning">{{ dash.shortlisted }}</h2>
        <p class="text-muted mb-0">Shortlisted</p>
      </div></div>
      <div class="col-md-3"><div class="card text-center p-3" style="border-left:4px solid #198754">
        <h2 class="fw-bold text-success">{{ dash.selected }}</h2>
        <p class="text-muted mb-0">Selected</p>
      </div></div>
    </div>

    <div class="card p-3">
      <h6 class="fw-bold mb-3">Recent Drives</h6>
      <div v-if="!dash.recent_drives?.length" class="text-muted text-center py-3">No drives yet</div>
      <div v-else>
        <div v-for="d in dash.recent_drives" :key="d.id" class="d-flex align-items-center justify-content-between border-bottom py-2">
          <div>
            <span class="fw-medium">{{ d.title }}</span>
            <span :class="`badge ms-2 ${ d.status==='approved'?'bg-success': d.status==='pending'?'bg-warning text-dark':'bg-secondary' }`">{{ d.status }}</span>
          </div>
          <router-link :to="`/company/drives/${d.id}`" class="btn btn-outline-primary btn-sm">View</router-link>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../../utils/api'

const dash = ref({ company: null, total_drives: 0, total_applications: 0, shortlisted: 0, selected: 0, recent_drives: [] })

onMounted(async () => {
  try { const res = await api.get('/company/dashboard'); dash.value = res.data }
  catch(e) { console.error(e) }
})
</script>
