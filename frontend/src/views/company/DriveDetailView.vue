<template>
  <div class="container py-4">
    <div class="d-flex align-items-center mb-3">
      <router-link to="/company/drives" class="btn btn-outline-secondary btn-sm me-3"><i class="bi bi-arrow-left"></i></router-link>
      <h4 class="fw-bold mb-0">{{ drive?.title }} – Applicants</h4>
    </div>

    <div class="card mb-3 p-3">
      <div class="row">
        <div class="col-auto"><select v-model="statusFilter" class="form-select form-select-sm" @change="fetchApps">
          <option value="">All</option>
          <option value="applied">Applied</option>
          <option value="shortlisted">Shortlisted</option>
          <option value="interview_scheduled">Interview Scheduled</option>
          <option value="selected">Selected</option>
          <option value="rejected">Rejected</option>
        </select></div>
        <div class="col-auto ms-auto">
          <span class="badge bg-light text-dark">{{ apps.length }} applicants</span>
        </div>
      </div>
    </div>

    <div v-if="loading" class="text-center py-5"><div class="spinner-border text-primary"></div></div>
    <div v-else class="row g-3">
      <div v-for="a in apps" :key="a.id" class="col-md-6">
        <div class="card p-3">
          <div class="d-flex justify-content-between align-items-start">
            <div>
              <h6 class="fw-bold mb-1">{{ a.student_name }}</h6>
              <p class="text-muted small mb-1">{{ a.student_roll }} · {{ a.student_branch }} · CGPA {{ a.student_cgpa }}</p>
            </div>
            <span :class="appBadge(a.status)">{{ a.status.replace('_',' ') }}</span>
          </div>
          <p class="text-muted small mb-2">Applied: {{ new Date(a.applied_at).toLocaleDateString() }}</p>
          <div v-if="a.feedback" class="alert alert-light py-1 px-2 mb-2"><small>{{ a.feedback }}</small></div>

          <!-- Status update -->
          <div class="border-top pt-2">
            <div class="row g-2">
              <div class="col-md-5">
                <select v-model="updates[a.id].status" class="form-select form-select-sm">
                  <option value="applied">Applied</option>
                  <option value="shortlisted">Shortlisted</option>
                  <option value="interview_scheduled">Interview Scheduled</option>
                  <option value="selected">Selected</option>
                  <option value="rejected">Rejected</option>
                </select>
              </div>
              <div class="col-md-7" v-if="updates[a.id].status === 'interview_scheduled'">
                <input v-model="updates[a.id].interview_date" type="datetime-local" class="form-control form-control-sm" />
              </div>
              <div class="col-md-7" v-if="updates[a.id].status === 'selected'">
                <input v-model.number="updates[a.id].offer_salary" type="number" class="form-control form-control-sm" placeholder="Offer salary (LPA)" />
              </div>
              <div class="col-12">
                <input v-model="updates[a.id].feedback" class="form-control form-control-sm" placeholder="Feedback (optional)" />
              </div>
              <div class="col-12">
                <button class="btn btn-primary btn-sm" @click="updateStatus(a.id)">Update Status</button>
              </div>
            </div>
          </div>
        </div>
      </div>
      <div v-if="!apps.length" class="col-12 text-center py-5 text-muted">No applications yet</div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import api from '../../utils/api'

const route = useRoute()
const driveId = route.params.id
const drive = ref(null)
const apps = ref([])
const loading = ref(false)
const statusFilter = ref('')
const updates = reactive({})

const appBadge = s => `badge ${ s==='applied'?'bg-primary': s==='shortlisted'?'bg-info': s==='interview_scheduled'?'bg-warning text-dark': s==='selected'?'bg-success':'bg-danger' }`

async function fetchApps() {
  loading.value = true
  try {
    const res = await api.get(`/company/drives/${driveId}/applications`, { params: { status: statusFilter.value } })
    apps.value = res.data.applications
    apps.value.forEach(a => {
      if (!updates[a.id]) updates[a.id] = { status: a.status, feedback: '', interview_date: '', offer_salary: null }
    })
  } catch(e) { console.error(e) }
  finally { loading.value = false }
}

async function updateStatus(appId) {
  try {
    await api.put(`/company/applications/${appId}/status`, updates[appId])
    await fetchApps()
  } catch(e) { alert(e.response?.data?.message || 'Update failed') }
}

onMounted(async () => {
  try {
    const res = await api.get('/company/drives')
    drive.value = res.data.drives.find(d => d.id == driveId)
  } catch(e) {}
  fetchApps()
})
</script>
