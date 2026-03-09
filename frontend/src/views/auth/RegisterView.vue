<template>
  <div class="min-vh-100 d-flex align-items-center justify-content-center bg-light py-5">
    <div class="container" style="max-width:540px">
      <div class="text-center mb-4">
        <div class="bg-primary rounded-3 d-inline-flex p-3 mb-3">
          <i class="bi bi-person-plus-fill text-white fs-2"></i>
        </div>
        <h2 class="fw-bold">Create Account</h2>
        <p class="text-muted">Join the Placement Portal</p>
      </div>

      <!-- Role tabs -->
      <ul class="nav nav-pills justify-content-center mb-4 gap-2">
        <li class="nav-item">
          <button class="nav-link px-4 py-2 rounded-pill" :class="{ active: role === 'student' }" @click="role = 'student'">
            <i class="bi bi-person-workspace me-1"></i>Student
          </button>
        </li>
        <li class="nav-item">
          <button class="nav-link px-4 py-2 rounded-pill" :class="{ active: role === 'company' }" @click="role = 'company'">
            <i class="bi bi-building me-1"></i>Company
          </button>
        </li>
      </ul>

      <div class="card border-0 shadow-sm rounded-4 p-4">
        <!-- Student Registration -->
        <form v-if="role === 'student'" @submit.prevent="registerStudent" novalidate>
          <div class="row g-3">
            <div class="col-md-6">
              <label class="form-label fw-semibold">Full Name <span class="text-danger">*</span></label>
              <input v-model="sf.name" type="text" class="form-control" :class="{ 'is-invalid': se.name }" placeholder="John Doe" required />
              <div class="invalid-feedback">{{ se.name }}</div>
            </div>
            <div class="col-md-6">
              <label class="form-label fw-semibold">Email <span class="text-danger">*</span></label>
              <input v-model="sf.email" type="email" class="form-control" :class="{ 'is-invalid': se.email }" placeholder="you@iitm.ac.in" required />
              <div class="invalid-feedback">{{ se.email }}</div>
            </div>
            <div class="col-md-6">
              <label class="form-label fw-semibold">Roll Number</label>
              <input v-model="sf.roll_number" type="text" class="form-control" placeholder="21f1000000" />
            </div>
            <div class="col-md-6">
              <label class="form-label fw-semibold">Branch</label>
              <select v-model="sf.branch" class="form-select">
                <option value="">Select Branch</option>
                <option>CS</option><option>DS</option><option>ES</option>
                <option>MA</option><option>HS</option><option>ME</option>
              </select>
            </div>
            <div class="col-md-6">
              <label class="form-label fw-semibold">Year</label>
              <select v-model="sf.year" class="form-select">
                <option value="">Select Year</option>
                <option :value="1">1st Year</option>
                <option :value="2">2nd Year</option>
                <option :value="3">3rd Year</option>
                <option :value="4">4th Year</option>
              </select>
            </div>
            <div class="col-md-6">
              <label class="form-label fw-semibold">CGPA</label>
              <input v-model.number="sf.cgpa" type="number" step="0.01" min="0" max="10" class="form-control" placeholder="8.5" />
            </div>
            <div class="col-12">
              <label class="form-label fw-semibold">Password <span class="text-danger">*</span></label>
              <input v-model="sf.password" type="password" class="form-control" :class="{ 'is-invalid': se.password }" placeholder="Min 8 characters" required />
              <div class="invalid-feedback">{{ se.password }}</div>
            </div>
          </div>

          <div v-if="errorMsg" class="alert alert-danger py-2 small mt-3">
            <i class="bi bi-exclamation-circle me-1"></i>{{ errorMsg }}
          </div>

          <button type="submit" class="btn btn-primary w-100 py-2 fw-semibold mt-3" :disabled="loading">
            <span v-if="loading" class="spinner-border spinner-border-sm me-2"></span>
            {{ loading ? 'Creating account...' : 'Register as Student' }}
          </button>
        </form>

        <!-- Company Registration -->
        <form v-else @submit.prevent="registerCompany" novalidate>
          <div class="row g-3">
            <div class="col-md-6">
              <label class="form-label fw-semibold">HR Name <span class="text-danger">*</span></label>
              <input v-model="cf.name" type="text" class="form-control" :class="{ 'is-invalid': ce.name }" placeholder="HR Manager Name" required />
              <div class="invalid-feedback">{{ ce.name }}</div>
            </div>
            <div class="col-md-6">
              <label class="form-label fw-semibold">Work Email <span class="text-danger">*</span></label>
              <input v-model="cf.email" type="email" class="form-control" :class="{ 'is-invalid': ce.email }" placeholder="hr@company.com" required />
              <div class="invalid-feedback">{{ ce.email }}</div>
            </div>
            <div class="col-12">
              <label class="form-label fw-semibold">Company Name <span class="text-danger">*</span></label>
              <input v-model="cf.company_name" type="text" class="form-control" :class="{ 'is-invalid': ce.company_name }" placeholder="Acme Corp" required />
              <div class="invalid-feedback">{{ ce.company_name }}</div>
            </div>
            <div class="col-md-6">
              <label class="form-label fw-semibold">Industry</label>
              <select v-model="cf.industry" class="form-select">
                <option value="">Select Industry</option>
                <option>Technology</option><option>Finance</option><option>Healthcare</option>
                <option>Education</option><option>Manufacturing</option><option>Consulting</option>
                <option>E-commerce</option><option>Other</option>
              </select>
            </div>
            <div class="col-md-6">
              <label class="form-label fw-semibold">Location</label>
              <input v-model="cf.location" type="text" class="form-control" placeholder="Bangalore, India" />
            </div>
            <div class="col-12">
              <label class="form-label fw-semibold">Website</label>
              <input v-model="cf.website" type="url" class="form-control" placeholder="https://company.com" />
            </div>
            <div class="col-12">
              <label class="form-label fw-semibold">Password <span class="text-danger">*</span></label>
              <input v-model="cf.password" type="password" class="form-control" :class="{ 'is-invalid': ce.password }" placeholder="Min 8 characters" required />
              <div class="invalid-feedback">{{ ce.password }}</div>
            </div>
          </div>

          <div class="alert alert-info py-2 small mt-3">
            <i class="bi bi-info-circle me-1"></i>Company registration requires admin approval before you can login.
          </div>

          <div v-if="errorMsg" class="alert alert-danger py-2 small">
            <i class="bi bi-exclamation-circle me-1"></i>{{ errorMsg }}
          </div>
          <div v-if="successMsg" class="alert alert-success py-2 small">
            <i class="bi bi-check-circle me-1"></i>{{ successMsg }}
          </div>

          <button type="submit" class="btn btn-success w-100 py-2 fw-semibold mt-1" :disabled="loading">
            <span v-if="loading" class="spinner-border spinner-border-sm me-2"></span>
            {{ loading ? 'Registering...' : 'Register Company' }}
          </button>
        </form>

        <hr class="my-3" />
        <p class="text-center text-muted small mb-0">
          Already have an account?
          <RouterLink to="/login" class="text-primary fw-semibold">Sign in</RouterLink>
        </p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/store/auth'

const router = useRouter()
const authStore = useAuthStore()
const role = ref('student')
const loading = ref(false)
const errorMsg = ref('')
const successMsg = ref('')

const sf = reactive({ name: '', email: '', password: '', roll_number: '', branch: '', year: '', cgpa: '' })
const se = reactive({ name: '', email: '', password: '' })

const cf = reactive({ name: '', email: '', password: '', company_name: '', industry: '', location: '', website: '' })
const ce = reactive({ name: '', email: '', password: '', company_name: '' })

async function registerStudent() {
  errorMsg.value = ''
  if (!sf.name) { se.name = 'Name is required'; return }
  if (!sf.email) { se.email = 'Email is required'; return }
  if (!sf.password || sf.password.length < 8) { se.password = 'Password must be at least 8 characters'; return }

  loading.value = true
  try {
    await authStore.registerStudent(sf)
    router.push('/student/dashboard')
  } catch (err) {
    errorMsg.value = err.response?.data?.error || 'Registration failed'
  } finally {
    loading.value = false
  }
}

async function registerCompany() {
  errorMsg.value = ''
  successMsg.value = ''
  if (!cf.name) { ce.name = 'Name is required'; return }
  if (!cf.email) { ce.email = 'Email is required'; return }
  if (!cf.company_name) { ce.company_name = 'Company name is required'; return }
  if (!cf.password || cf.password.length < 8) { ce.password = 'Password must be at least 8 characters'; return }

  loading.value = true
  try {
    await authStore.registerCompany(cf)
    successMsg.value = 'Company registered successfully! Please wait for admin approval before logging in.'
    Object.keys(cf).forEach(k => cf[k] = '')
  } catch (err) {
    errorMsg.value = err.response?.data?.error || 'Registration failed'
  } finally {
    loading.value = false
  }
}
</script>
