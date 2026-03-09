<template>
  <div class="min-vh-100 d-flex align-items-center py-4" style="background: linear-gradient(135deg, #1e3a5f, #2d6a9f);">
    <div class="container">
      <div class="row justify-content-center">
        <div class="col-md-7">
          <div class="card shadow-lg p-4">
            <div class="text-center mb-3">
              <i class="bi bi-mortarboard-fill text-success" style="font-size:2.5rem"></i>
              <h4 class="fw-bold mt-2">Student Registration</h4>
            </div>
            <div v-if="error" class="alert alert-danger">{{ error }}</div>
            <div v-if="success" class="alert alert-success">{{ success }}</div>
            <div class="row g-3">
              <div class="col-md-6">
                <label class="form-label">Full Name *</label>
                <input v-model="form.name" class="form-control" placeholder="John Doe" required />
              </div>
              <div class="col-md-6">
                <label class="form-label">Roll Number *</label>
                <input v-model="form.roll_number" class="form-control" placeholder="21CS001" required />
              </div>
              <div class="col-12">
                <label class="form-label">Email Address *</label>
                <input v-model="form.email" type="email" class="form-control" placeholder="student@college.edu" required />
              </div>
              <div class="col-md-6">
                <label class="form-label">Password *</label>
                <input v-model="form.password" type="password" class="form-control" placeholder="Min 6 characters" required />
              </div>
              <div class="col-md-6">
                <label class="form-label">Phone</label>
                <input v-model="form.phone" class="form-control" placeholder="+91 98765 43210" />
              </div>
              <div class="col-md-4">
                <label class="form-label">Branch</label>
                <select v-model="form.branch" class="form-select">
                  <option value="">Select Branch</option>
                  <option>Computer Science</option>
                  <option>Information Technology</option>
                  <option>Electronics</option>
                  <option>Mechanical</option>
                  <option>Civil</option>
                  <option>Electrical</option>
                </select>
              </div>
              <div class="col-md-4">
                <label class="form-label">Year</label>
                <select v-model="form.year" class="form-select">
                  <option :value="1">1st Year</option>
                  <option :value="2">2nd Year</option>
                  <option :value="3">3rd Year</option>
                  <option :value="4">4th Year</option>
                </select>
              </div>
              <div class="col-md-4">
                <label class="form-label">CGPA</label>
                <input v-model.number="form.cgpa" type="number" step="0.01" min="0" max="10" class="form-control" placeholder="8.5" />
              </div>
            </div>
            <button class="btn btn-success w-100 py-2 mt-4 fw-bold" @click="register" :disabled="loading">
              <span v-if="loading" class="spinner-border spinner-border-sm me-2"></span>
              {{ loading ? 'Registering...' : 'Create Student Account' }}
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

const form = ref({ name:'', email:'', password:'', roll_number:'', branch:'', year:4, cgpa:0, phone:'' })
const error = ref('')
const success = ref('')
const loading = ref(false)

async function register() {
  if (!form.value.name || !form.value.email || !form.value.password || !form.value.roll_number) {
    error.value = 'Please fill in all required fields'; return
  }
  loading.value = true; error.value = ''
  try {
    await api.post('/auth/register/student', form.value)
    success.value = 'Registration successful! You can now login.'
    form.value = { name:'', email:'', password:'', roll_number:'', branch:'', year:4, cgpa:0, phone:'' }
  } catch (e) {
    error.value = e.response?.data?.message || 'Registration failed'
  } finally { loading.value = false }
}
</script>
