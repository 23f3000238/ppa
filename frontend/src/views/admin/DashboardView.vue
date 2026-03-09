<template>
  <div class="container py-4">
    <div class="d-flex align-items-center mb-4">
      <div>
        <h3 class="fw-bold mb-0"><i class="bi bi-speedometer2 me-2 text-primary"></i>Admin Dashboard</h3>
        <p class="text-muted small mb-0">Institute Placement Cell Overview</p>
      </div>
    </div>

    <div class="row g-4 mb-4">
      <div class="col-md-3"><div class="card text-center p-3" style="border-left:4px solid #0d6efd">
        <i class="bi bi-people-fill text-primary mb-2" style="font-size:2rem"></i>
        <h2 class="fw-bold text-primary">{{ stats.total_students }}</h2>
        <p class="text-muted mb-0">Total Students</p>
      </div></div>
      <div class="col-md-3"><div class="card text-center p-3" style="border-left:4px solid #198754">
        <i class="bi bi-building-fill text-success mb-2" style="font-size:2rem"></i>
        <h2 class="fw-bold text-success">{{ stats.approved_companies }}</h2>
        <p class="text-muted mb-0">Active Companies</p>
        <small class="text-warning">{{ stats.pending_companies }} pending</small>
      </div></div>
      <div class="col-md-3"><div class="card text-center p-3" style="border-left:4px solid #ffc107">
        <i class="bi bi-briefcase-fill text-warning mb-2" style="font-size:2rem"></i>
        <h2 class="fw-bold text-warning">{{ stats.approved_drives }}</h2>
        <p class="text-muted mb-0">Active Drives</p>
        <small class="text-muted">{{ stats.pending_drives }} pending</small>
      </div></div>
      <div class="col-md-3"><div class="card text-center p-3" style="border-left:4px solid #0dcaf0">
        <i class="bi bi-trophy-fill text-info mb-2" style="font-size:2rem"></i>
        <h2 class="fw-bold text-info">{{ stats.selected_count }}</h2>
        <p class="text-muted mb-0">Placements</p>
        <small class="text-muted">{{ stats.total_applications }} total apps</small>
      </div></div>
    </div>

    <!-- Quick actions -->
    <div class="row g-3">
      <div class="col-md-6">
        <div class="card p-3">
          <h6 class="fw-bold mb-3"><i class="bi bi-clock me-2 text-warning"></i>Pending Approvals</h6>
          <div class="d-flex gap-2">
            <router-link to="/admin/companies?status=pending" class="btn btn-outline-warning btn-sm">
              <i class="bi bi-building me-1"></i>{{ stats.pending_companies }} Companies
            </router-link>
            <router-link to="/admin/drives?status=pending" class="btn btn-outline-primary btn-sm">
              <i class="bi bi-briefcase me-1"></i>{{ stats.pending_drives }} Drives
            </router-link>
          </div>
        </div>
      </div>
      <div class="col-md-6">
        <div class="card p-3">
          <h6 class="fw-bold mb-3"><i class="bi bi-bar-chart me-2 text-info"></i>Quick Actions</h6>
          <div class="d-flex gap-2 flex-wrap">
            <router-link to="/admin/students" class="btn btn-outline-secondary btn-sm">View All Students</router-link>
            <router-link to="/admin/applications" class="btn btn-outline-secondary btn-sm">All Applications</router-link>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../../utils/api'

const stats = ref({ total_students:0, total_companies:0, approved_companies:0, pending_companies:0, total_drives:0, approved_drives:0, pending_drives:0, total_applications:0, selected_count:0 })

onMounted(async () => {
  try {
    const res = await api.get('/admin/dashboard')
    stats.value = res.data
  } catch(e) { console.error(e) }
})
</script>
