<template>
  <div style="max-width:700px">
    <div class="mb-4 d-flex gap-2 align-items-center">
      <RouterLink :to="`/company/drives/${$route.params.id}`" class="btn btn-outline-secondary btn-sm">
        <i class="bi bi-arrow-left"></i>
      </RouterLink>
      <h4 class="fw-bold mb-0">Edit Placement Drive</h4>
    </div>

    <div v-if="loading" class="text-center py-5"><div class="spinner-border"></div></div>
    <div v-else class="card border-0 shadow-sm rounded-3 p-4">
      <form @submit.prevent="save">
        <div class="row g-3">
          <div class="col-md-8">
            <label class="form-label fw-semibold">Job Title</label>
            <input v-model="form.job_title" class="form-control" required />
          </div>
          <div class="col-md-4">
            <label class="form-label fw-semibold">Job Type</label>
            <select v-model="form.job_type" class="form-select">
              <option>Full-time</option><option>Internship</option><option>Part-time</option>
            </select>
          </div>
          <div class="col-12">
            <label class="form-label fw-semibold">Job Description</label>
            <textarea v-model="form.job_description" class="form-control" rows="3"></textarea>
          </div>
          <div class="col-md-6">
            <label class="form-label fw-semibold">Location</label>
            <input v-model="form.location" class="form-control" />
          </div>
          <div class="col-md-3">
            <label class="form-label fw-semibold">Min Salary</label>
            <input v-model.number="form.salary_min" type="number" class="form-control" />
          </div>
          <div class="col-md-3">
            <label class="form-label fw-semibold">Max Salary</label>
            <input v-model.number="form.salary_max" type="number" class="form-control" />
          </div>
          <div class="col-md-4">
            <label class="form-label fw-semibold">Min CGPA</label>
            <input v-model.number="form.min_cgpa" type="number" step="0.1" class="form-control" />
          </div>
          <div class="col-md-8">
            <label class="form-label fw-semibold">Application Deadline</label>
            <input v-model="form.application_deadline" type="datetime-local" class="form-control" />
          </div>
        </div>

        <div v-if="successMsg" class="alert alert-success py-2 small mt-3">{{ successMsg }}</div>
        <div v-if="errorMsg" class="alert alert-danger py-2 small mt-3">{{ errorMsg }}</div>

        <div class="mt-3 d-flex gap-2">
          <button type="submit" class="btn btn-primary" :disabled="saving">
            <span v-if="saving" class="spinner-border spinner-border-sm me-1"></span>
            Save Changes
          </button>
          <RouterLink :to="`/company/drives/${$route.params.id}`" class="btn btn-outline-secondary">Cancel</RouterLink>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import api from '@/utils/api'

const route = useRoute()
const router = useRouter()
const loading = ref(true)
const saving = ref(false)
const successMsg = ref('')
const errorMsg = ref('')
const form = ref({})

onMounted(async () => {
  try {
    const res = await api.get(`/company/drives/${route.params.id}`)
    const d = res.data
    form.value = {
      job_title: d.job_title,
      job_type: d.job_type,
      job_description: d.job_description,
      location: d.location,
      salary_min: d.salary_min,
      salary_max: d.salary_max,
      min_cgpa: d.min_cgpa,
      application_deadline: d.application_deadline ? d.application_deadline.slice(0, 16) : '',
    }
  } catch {} finally { loading.value = false }
})

async function save() {
  saving.value = true
  errorMsg.value = ''
  try {
    const payload = { ...form.value }
    if (payload.application_deadline) payload.application_deadline = new Date(payload.application_deadline).toISOString()
    await api.put(`/company/drives/${route.params.id}`, payload)
    successMsg.value = 'Drive updated!'
    setTimeout(() => router.push(`/company/drives/${route.params.id}`), 1200)
  } catch (e) {
    errorMsg.value = e.response?.data?.error || 'Update failed'
  } finally { saving.value = false }
}
</script>
