<template>
  <div class="container py-4">
    <div class="row justify-content-center">
      <div class="col-md-8">
        <div class="card p-4">
          <h4 class="fw-bold mb-4"><i class="bi bi-plus-circle me-2 text-primary"></i>Create Placement Drive</h4>
          <div v-if="error" class="alert alert-danger">{{ error }}</div>
          <div v-if="success" class="alert alert-success">{{ success }}</div>

          <div class="row g-3">
            <div class="col-12">
              <label class="form-label fw-medium">Job Title *</label>
              <input v-model="form.title" class="form-control" placeholder="Software Engineer - Backend" required />
            </div>
            <div class="col-md-6">
              <label class="form-label">Job Type</label>
              <select v-model="form.job_type" class="form-select">
                <option>Full-time</option><option>Internship</option><option>Contract</option>
              </select>
            </div>
            <div class="col-md-6">
              <label class="form-label">Location</label>
              <input v-model="form.location" class="form-control" placeholder="Bengaluru / Remote" />
            </div>
            <div class="col-12">
              <label class="form-label">Job Description</label>
              <textarea v-model="form.description" class="form-control" rows="4" placeholder="Describe the role, responsibilities..."></textarea>
            </div>
            <div class="col-md-6">
              <label class="form-label">Min Salary (₹ LPA)</label>
              <input v-model.number="form.salary_min" type="number" class="form-control" placeholder="6" />
            </div>
            <div class="col-md-6">
              <label class="form-label">Max Salary (₹ LPA)</label>
              <input v-model.number="form.salary_max" type="number" class="form-control" placeholder="12" />
            </div>
            <div class="col-12">
              <label class="form-label">Required Skills</label>
              <input v-model="form.skills_required" class="form-control" placeholder="Python, Django, PostgreSQL, REST APIs" />
            </div>
            <div class="col-md-4">
              <label class="form-label">Min CGPA</label>
              <input v-model.number="form.min_cgpa" type="number" step="0.1" min="0" max="10" class="form-control" placeholder="7.0" />
            </div>
            <div class="col-md-4">
              <label class="form-label">Eligible Branches</label>
              <input v-model="form.eligible_branches" class="form-control" placeholder="Computer Science,IT" />
              <small class="text-muted">Comma-separated, blank = all</small>
            </div>
            <div class="col-md-4">
              <label class="form-label">Eligible Years</label>
              <input v-model="form.eligible_years" class="form-control" placeholder="3,4" />
              <small class="text-muted">Comma-separated year numbers</small>
            </div>
            <div class="col-md-6">
              <label class="form-label fw-medium">Application Deadline *</label>
              <input v-model="form.application_deadline" type="datetime-local" class="form-control" required />
            </div>
            <div class="col-md-6">
              <label class="form-label">Drive Date</label>
              <input v-model="form.drive_date" type="datetime-local" class="form-control" />
            </div>
          </div>

          <div class="d-flex gap-2 mt-4">
            <button class="btn btn-primary px-4" @click="submit" :disabled="loading">
              <span v-if="loading" class="spinner-border spinner-border-sm me-2"></span>
              {{ loading ? 'Submitting...' : 'Create Drive' }}
            </button>
            <router-link to="/company/drives" class="btn btn-outline-secondary">Cancel</router-link>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import api from '../../utils/api'

const router = useRouter()
const form = ref({ title:'', description:'', job_type:'Full-time', location:'', salary_min:null, salary_max:null, skills_required:'', min_cgpa:0, eligible_branches:'', eligible_years:'', application_deadline:'', drive_date:'' })
const error = ref('')
const success = ref('')
const loading = ref(false)

async function submit() {
  if (!form.value.title || !form.value.application_deadline) { error.value = 'Title and deadline are required'; return }
  loading.value = true; error.value = ''
  try {
    await api.post('/company/drives', form.value)
    success.value = 'Drive created! Awaiting admin approval.'
    setTimeout(() => router.push('/company/drives'), 1500)
  } catch(e) { error.value = e.response?.data?.message || 'Failed to create drive' }
  finally { loading.value = false }
}
</script>
