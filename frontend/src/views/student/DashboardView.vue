<template>
  <div class="container py-4">
    <div class="d-flex align-items-center justify-content-between mb-4">
      <div>
        <h3 class="fw-bold mb-0">
          <i class="bi bi-person-circle me-2 text-primary"></i>
          Welcome, {{ dash.student?.name || 'Student' }}!
        </h3>
        <p class="text-muted small mb-0">{{ dash.student?.roll_number }} · {{ dash.student?.branch }} · Year {{ dash.student?.year }} · CGPA {{ dash.student?.cgpa }}</p>
      </div>
      <router-link to="/student/drives" class="btn btn-primary">
        <i class="bi bi-briefcase me-2"></i>Browse Drives
      </router-link>
    </div>

    <div class="row g-4 mb-4">
      <div class="col-md-3"><div class="card text-center p-3" style="border-left:4px solid #0d6efd">
        <h2 class="fw-bold text-primary">{{ dash.total_applications }}</h2>
        <p class="text-muted mb-0">Applied</p>
      </div></div>
      <div class="col-md-3"><div class="card text-center p-3" style="border-left:4px solid #0dcaf0">
        <h2 class="fw-bold text-info">{{ dash.shortlisted }}</h2>
        <p class="text-muted mb-0">Shortlisted</p>
      </div></div>
      <div class="col-md-3"><div class="card text-center p-3" style="border-left:4px solid #198754">
        <h2 class="fw-bold text-success">{{ dash.selected }}</h2>
        <p class="text-muted mb-0">Selected</p>
      </div></div>
      <div class="col-md-3"><div class="card text-center p-3" style="border-left:4px solid #dc3545">
        <h2 class="fw-bold text-danger">{{ dash.rejected }}</h2>
        <p class="text-muted mb-0">Rejected</p>
      </div></div>
    </div>

    <div class="card p-3">
      <h6 class="fw-bold mb-3"><i class="bi bi-clock-history me-2 text-warning"></i>Upcoming Deadlines</h6>
      <div v-if="!dash.upcoming_deadlines?.length" class="text-muted text-center py-3">No upcoming drives</div>
      <div v-else>
        <div v-for="d in dash.upcoming_deadlines" :key="d.id" class="d-flex justify-content-between align-items-center border-bottom py-2">
          <div>
            <span class="fw-medium">{{ d.title }}</span>
            <span class="text-muted ms-2 small">@ {{ d.company_name }}</span>
          </div>
          <div class="d-flex align-items-center gap-2">
            <span class="badge bg-warning text-dark small">{{ daysLeft(d.application_deadline) }} days left</span>
            <router-link :to="`/student/drives/${d.id}`" class="btn btn-outline-primary btn-sm">Apply</router-link>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../../utils/api'

const dash = ref({ student: null, total_applications:0, shortlisted:0, selected:0, rejected:0, upcoming_deadlines:[] })

function daysLeft(deadline) {
  const diff = new Date(deadline) - new Date()
  return Math.max(0, Math.ceil(diff / (1000 * 60 * 60 * 24)))
}

onMounted(async () => {
  try { const res = await api.get('/student/dashboard'); dash.value = res.data }
  catch(e) { console.error(e) }
})
</script>
