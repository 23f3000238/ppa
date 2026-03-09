<template>
  <div class="min-vh-100 d-flex align-items-center py-4" style="background: linear-gradient(135deg, #1e3a5f, #2d6a9f);">
    <div class="container">
      <div class="row justify-content-center">
        <div class="col-md-7">
          <div class="card shadow-lg p-4">
            <div class="text-center mb-3">
              <i class="bi bi-building-fill text-primary" style="font-size:2.5rem"></i>
              <h4 class="fw-bold mt-2">Company Registration</h4>
              <p class="text-muted small">Your account will be reviewed by admin before approval</p>
            </div>
            <div v-if="error" class="alert alert-danger">{{ error }}</div>
            <div v-if="success" class="alert alert-success">{{ success }}</div>
            <div class="row g-3">
              <div class="col-12">
                <label class="form-label">Company Name *</label>
                <input v-model="form.name" class="form-control" placeholder="Acme Technologies Pvt Ltd" required />
              </div>
              <div class="col-md-6">
                <label class="form-label">Email Address *</label>
                <input v-model="form.email" type="email" class="form-control" placeholder="hr@company.com" required />
              </div>
              <div class="col-md-6">
                <label class="form-label">Password *</label>
                <input v-model="form.password" type="password" class="form-control" placeholder="Min 6 characters" required />
              </div>
              <div class="col-md-6">
                <label class="form-label">Industry</label>
                <select v-model="form.industry" class="form-select">
                  <option value="">Select Industry</option>
                  <option>Information Technology</option>
                  <option>Finance</option>
                  <option>Consulting</option>
                  <option>E-Commerce</option>
                  <option>Manufacturing</option>
                  <option>Healthcare</option>
                  <option>Education</option>
                  <option>Other</option>
                </select>
              </div>
              <div class="col-md-6">
                <label class="form-label">Location</label>
                <input v-model="form.location" class="form-control" placeholder="Bengaluru, Karnataka" />
              </div>
              <div class="col-md-6">
                <label class="form-label">HR Contact Name</label>
                <input v-model="form.hr_name" class="form-control" placeholder="Jane Smith" />
              </div>
              <div class="col-md-6">
                <label class="form-label">HR Phone</label>
                <input v-model="form.hr_contact" class="form-control" placeholder="+91 98765 43210" />
              </div>
              <div class="col-12">
                <label class="form-label">Website</label>
                <input v-model="form.website" class="form-control" placeholder="https://www.company.com" />
              </div>
              <div class="col-12">
                <label class="form-label">Company Description</label>
                <textarea v-model="form.description" class="form-control" rows="3" placeholder="Brief description of your company..."></textarea>
              </div>
            </div>
            <button class="btn btn-primary w-100 py-2 mt-4 fw-bold" @click="register" :disabled="loading">
              <span v-if="loading" class="spinner-border spinner-border-sm me-2"></span>
              {{ loading ? 'Submitting...' : 'Submit for Approval' }}
            </button>
            <p class="text-center mt-3 mb-0">
              Already have an account? <router-link to="/login">Sign In</router-link>
            </p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import api from '../utils/api'

const form = ref({ name:'', email:'', password:'', industry:'', location:'', hr_name:'', hr_contact:'', website:'', description:'' })
const error = ref('')
const success = ref('')
const loading = ref(false)

async function register() {
  if (!form.value.name || !form.value.email || !form.value.password) {
    error.value = 'Company name, email and password are required'; return
  }
  loading.value = true; error.value = ''
  try {
    await api.post('/auth/register/company', form.value)
    success.value = 'Registration submitted! Admin will review and approve your account.'
    form.value = { name:'', email:'', password:'', industry:'', location:'', hr_name:'', hr_contact:'', website:'', description:'' }
  } catch (e) {
    error.value = e.response?.data?.message || 'Registration failed'
  } finally { loading.value = false }
}
</script>
