<template>
  <div class="container py-4">
    <div class="row justify-content-center">
      <div class="col-md-8">
        <div class="card p-4">
          <h4 class="fw-bold mb-4"><i class="bi bi-building me-2 text-primary"></i>Company Profile</h4>
          <div v-if="success" class="alert alert-success">{{ success }}</div>
          <div v-if="error" class="alert alert-danger">{{ error }}</div>
          <div class="row g-3">
            <div class="col-12"><label class="form-label fw-medium">Company Name *</label>
              <input v-model="form.name" class="form-control" /></div>
            <div class="col-md-6"><label class="form-label">Industry</label>
              <input v-model="form.industry" class="form-control" /></div>
            <div class="col-md-6"><label class="form-label">Location</label>
              <input v-model="form.location" class="form-control" /></div>
            <div class="col-md-6"><label class="form-label">HR Name</label>
              <input v-model="form.hr_name" class="form-control" /></div>
            <div class="col-md-6"><label class="form-label">HR Contact</label>
              <input v-model="form.hr_contact" class="form-control" /></div>
            <div class="col-12"><label class="form-label">Website</label>
              <input v-model="form.website" class="form-control" /></div>
            <div class="col-12"><label class="form-label">Description</label>
              <textarea v-model="form.description" class="form-control" rows="4"></textarea></div>
          </div>
          <button class="btn btn-primary mt-4" @click="save" :disabled="loading">
            <span v-if="loading" class="spinner-border spinner-border-sm me-2"></span>Save Changes
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../../utils/api'

const form = ref({ name:'', industry:'', location:'', hr_name:'', hr_contact:'', website:'', description:'' })
const loading = ref(false)
const success = ref('')
const error = ref('')

onMounted(async () => {
  try { const res = await api.get('/company/profile'); Object.assign(form.value, res.data.company) }
  catch(e) { console.error(e) }
})

async function save() {
  loading.value = true; success.value = ''; error.value = ''
  try { await api.put('/company/profile', form.value); success.value = 'Profile updated successfully!' }
  catch(e) { error.value = e.response?.data?.message || 'Update failed' }
  finally { loading.value = false }
}
</script>
