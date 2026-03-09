<template>
  <div class="container py-4">
    <div class="d-flex align-items-center mb-3">
      <router-link to="/student/drives" class="btn btn-outline-secondary btn-sm me-3"><i class="bi bi-arrow-left"></i></router-link>
      <h4 class="fw-bold mb-0">Drive Details</h4>
    </div>

    <div v-if="loading" class="text-center py-5"><div class="spinner-border text-primary"></div></div>
    <div v-else-if="drive">
      <div class="card p-4 mb-3">
        <div class="row">
          <div class="col-md-8">
            <h4 class="fw-bold">{{ drive.title }}</h4>
            <h6 class="text-primary"><i class="bi bi-building me-2"></i>{{ drive.company_name }}</h6>
            <div class="d-flex flex-wrap gap-2 my-3">
              <span class="badge bg-light text-dark px-3 py-2"><i class="bi bi-briefcase me-1"></i>{{ drive.job_type }}</span>
              <span class="badge bg-light text-dark px-3 py-2"><i class="bi bi-geo-alt me-1"></i>{{ drive.location || 'Not specified' }}</span>
              <span v-if="drive.salary_min" class="badge bg-success px-3 py-2">₹{{ drive.salary_min }} - {{ drive.salary_max }} LPA</span>
            </div>
          </div>
          <div class="col-md-4 text-md-end">
            <div v-if="drive.already_applied" class="alert alert-success py-2">
              <i class="bi bi-check-circle me-2"></i>You've already applied
              <div class="mt-1"><span :class="appBadge(drive.application?.status)">{{ drive.application?.status?.replace('_',' ') }}</span></div>
            </div>
            <div v-else>
              <button v-if="drive.is_eligible" class="btn btn-primary btn-lg px-4" @click="apply" :disabled="applying">
                <span v-if="applying" class="spinner-border spinner-border-sm me-2"></span>
                {{ applying ? 'Applying...' : 'Apply Now' }}
              </button>
              <div v-else class="alert alert-warning py-2"><i class="bi bi-exclamation-triangle me-2"></i>You don't meet the eligibility criteria</div>
            </div>
          </div>
        </div>

        <hr>
        <h6 class="fw-bold">Job Description</h6>
        <p class="text-muted">{{ drive.description || 'No description provided.' }}</p>

        <div class="row mt-3">
          <div class="col-md-6">
            <h6 class="fw-bold">Required Skills</h6>
            <div class="d-flex flex-wrap gap-1">
              <span v-for="s in (drive.skills_required||'').split(',')" :key="s" class="badge bg-primary-subtle text-primary-emphasis">{{ s.trim() }}</span>
            </div>
          </div>
          <div class="col-md-6">
            <h6 class="fw-bold">Eligibility Criteria</h6>
            <ul class="list-unstyled text-muted small">
              <li><i class="bi bi-star me-2"></i>Min CGPA: <strong>{{ drive.min_cgpa || 'Any' }}</strong></li>
              <li><i class="bi bi-mortarboard me-2"></i>Branches: <strong>{{ drive.eligible_branches || 'All' }}</strong></li>
              <li><i class="bi bi-calendar me-2"></i>Years: <strong>{{ drive.eligible_years || 'All' }}</strong></li>
              <li><i class="bi bi-clock me-2"></i>Deadline: <strong>{{ new Date(drive.application_deadline).toLocaleDateString() }}</strong></li>
            </ul>
          </div>
        </div>
      </div>

      <!-- Application status card if applied -->
      <div v-if="drive.application" class="card p-3 border-success">
        <h6 class="fw-bold text-success"><i class="bi bi-file-text me-2"></i>Your Application Status</h6>
        <div class="row g-2">
          <div class="col-md-3"><small class="text-muted d-block">Status</small><span :class="appBadge(drive.application.status)">{{ drive.application.status.replace('_',' ') }}</span></div>
          <div class="col-md-3"><small class="text-muted d-block">Applied</small><strong>{{ new Date(drive.application.applied_at).toLocaleDateString() }}</strong></div>
          <div v-if="drive.application.interview_date" class="col-md-3"><small class="text-muted d-block">Interview</small><strong>{{ new Date(drive.application.interview_date).toLocaleString() }}</strong></div>
          <div v-if="drive.application.offer_salary" class="col-md-3"><small class="text-muted d-block">Offer</small><strong>₹{{ drive.application.offer_salary }} LPA</strong></div>
          <div v-if="drive.application.feedback" class="col-12"><small class="text-muted">Feedback:</small><p class="mb-0">{{ drive.application.feedback }}</p></div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import api from '../../utils/api'

const route = useRoute()
const drive = ref(null)
const loading = ref(false)
const applying = ref(false)

const appBadge = s => `badge ${ s==='applied'?'bg-primary': s==='shortlisted'?'bg-info': s==='interview_scheduled'?'bg-warning text-dark': s==='selected'?'bg-success':'bg-danger' }`

async function fetchDrive() {
  loading.value = true
  try { const res = await api.get(`/student/drives/${route.params.id}`); drive.value = res.data.drive }
  catch(e) { console.error(e) }
  finally { loading.value = false }
}

async function apply() {
  applying.value = true
  try {
    await api.post(`/student/apply/${route.params.id}`)
    await fetchDrive()
  } catch(e) { alert(e.response?.data?.message || 'Application failed') }
  finally { applying.value = false }
}

onMounted(fetchDrive)
</script>
