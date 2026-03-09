<template>
  <div class="container py-4">
    <h3 class="fw-bold mb-4"><i class="bi bi-briefcase me-2 text-primary"></i>Available Placement Drives</h3>

    <div class="card mb-4 p-3">
      <div class="row g-2">
        <div class="col-md-5">
          <div class="input-group">
            <span class="input-group-text"><i class="bi bi-search"></i></span>
            <input v-model="search" class="form-control" placeholder="Search drives, companies, skills..." @input="fetchDrives" />
          </div>
        </div>
        <div class="col-md-3 d-flex align-items-center">
          <div class="form-check">
            <input v-model="eligibleOnly" class="form-check-input" type="checkbox" id="eligCheck" @change="fetchDrives" />
            <label class="form-check-label" for="eligCheck">Eligible drives only</label>
          </div>
        </div>
        <div class="col-md-4 text-end">
          <span class="badge bg-light text-dark">{{ drives.length }} drives available</span>
        </div>
      </div>
    </div>

    <div v-if="loading" class="text-center py-5"><div class="spinner-border text-primary"></div></div>
    <div v-else class="row g-3">
      <div v-for="d in drives" :key="d.id" class="col-md-6">
        <div class="card h-100 p-3" :class="d.already_applied ? 'border-success' : ''">
          <div class="d-flex justify-content-between align-items-start mb-2">
            <div>
              <h6 class="fw-bold mb-1">{{ d.title }}</h6>
              <p class="text-primary small mb-0 fw-medium"><i class="bi bi-building me-1"></i>{{ d.company_name }}</p>
            </div>
            <div class="text-end">
              <span v-if="d.already_applied" class="badge bg-success d-block mb-1">Applied ✓</span>
              <span v-if="!d.is_eligible" class="badge bg-warning text-dark d-block">Not Eligible</span>
            </div>
          </div>
          <div class="d-flex flex-wrap gap-1 mb-2">
            <span class="badge bg-light text-dark">{{ d.job_type }}</span>
            <span class="badge bg-light text-dark"><i class="bi bi-geo-alt me-1"></i>{{ d.location || 'Remote' }}</span>
            <span v-if="d.salary_min" class="badge bg-light text-dark">₹{{ d.salary_min }}-{{ d.salary_max }} LPA</span>
          </div>
          <p class="text-muted small mb-2">{{ (d.description || '').substring(0, 100) }}{{ d.description?.length > 100 ? '...' : '' }}</p>
          <div class="d-flex flex-wrap gap-1 mb-3">
            <span v-for="skill in (d.skills_required||'').split(',').slice(0,3)" :key="skill" class="badge bg-primary-subtle text-primary-emphasis" style="font-size:.7rem">{{ skill.trim() }}</span>
          </div>
          <div class="d-flex justify-content-between align-items-center mt-auto border-top pt-2">
            <small class="text-muted">Deadline: <strong>{{ new Date(d.application_deadline).toLocaleDateString() }}</strong></small>
            <router-link :to="`/student/drives/${d.id}`" class="btn btn-primary btn-sm">View & Apply</router-link>
          </div>
        </div>
      </div>
      <div v-if="!drives.length && !loading" class="col-12 text-center py-5 text-muted">
        <i class="bi bi-search" style="font-size:3rem;opacity:.3"></i>
        <p class="mt-2">No drives found matching your criteria</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../../utils/api'

const drives = ref([])
const loading = ref(false)
const search = ref('')
const eligibleOnly = ref(false)

async function fetchDrives() {
  loading.value = true
  try {
    const res = await api.get('/student/drives', { params: { search: search.value, eligible_only: eligibleOnly.value } })
    drives.value = res.data.drives
  } catch(e) { console.error(e) }
  finally { loading.value = false }
}
onMounted(fetchDrives)
</script>
