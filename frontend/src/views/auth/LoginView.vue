<template>
  <div class="min-vh-100 d-flex align-items-center justify-content-center bg-light py-5">
    <div class="container" style="max-width:440px">
      <div class="text-center mb-4">
        <div class="bg-primary rounded-3 d-inline-flex p-3 mb-3">
          <i class="bi bi-mortarboard-fill text-white fs-2"></i>
        </div>
        <h2 class="fw-bold">Welcome Back</h2>
        <p class="text-muted">Sign in to your Placement Portal account</p>
      </div>

      <div class="card border-0 shadow-sm rounded-4 p-4">
        <form @submit.prevent="handleLogin" novalidate>
          <div class="mb-3">
            <label class="form-label fw-semibold">Email address</label>
            <div class="input-group">
              <span class="input-group-text bg-light border-end-0">
                <i class="bi bi-envelope text-muted"></i>
              </span>
              <input v-model="form.email" type="email" class="form-control border-start-0"
                :class="{ 'is-invalid': errors.email }" placeholder="you@example.com" required />
              <div class="invalid-feedback">{{ errors.email }}</div>
            </div>
          </div>

          <div class="mb-4">
            <label class="form-label fw-semibold">Password</label>
            <div class="input-group">
              <span class="input-group-text bg-light border-end-0">
                <i class="bi bi-lock text-muted"></i>
              </span>
              <input v-model="form.password" :type="showPassword ? 'text' : 'password'"
                class="form-control border-start-0 border-end-0"
                :class="{ 'is-invalid': errors.password }" placeholder="••••••••" required />
              <button type="button" class="input-group-text bg-light" @click="showPassword = !showPassword">
                <i :class="showPassword ? 'bi bi-eye-slash' : 'bi bi-eye'" class="text-muted"></i>
              </button>
              <div class="invalid-feedback">{{ errors.password }}</div>
            </div>
          </div>

          <div v-if="errorMsg" class="alert alert-danger py-2 small">
            <i class="bi bi-exclamation-circle me-1"></i>{{ errorMsg }}
          </div>

          <button type="submit" class="btn btn-primary w-100 py-2 fw-semibold" :disabled="loading">
            <span v-if="loading" class="spinner-border spinner-border-sm me-2"></span>
            {{ loading ? 'Signing in...' : 'Sign In' }}
          </button>
        </form>

        <hr class="my-3" />
        <p class="text-center text-muted small mb-0">
          Don't have an account?
          <RouterLink to="/register" class="text-primary fw-semibold">Register here</RouterLink>
        </p>
        <p class="text-center mt-2 mb-0">
          <RouterLink to="/" class="text-muted small"><i class="bi bi-arrow-left me-1"></i>Back to Home</RouterLink>
        </p>
      </div>

      <!-- Demo credentials -->
      <div class="card border-0 bg-primary bg-opacity-10 rounded-3 p-3 mt-3">
        <p class="small fw-semibold text-primary mb-2"><i class="bi bi-info-circle me-1"></i>Demo Credentials</p>
        <div class="row g-1 small text-muted">
          <div class="col-12"><strong>Admin:</strong> admin@placement.iitm.ac.in / Admin@123</div>
        </div>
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
const loading = ref(false)
const errorMsg = ref('')
const showPassword = ref(false)

const form = reactive({ email: '', password: '' })
const errors = reactive({ email: '', password: '' })

function validate() {
  errors.email = ''
  errors.password = ''
  let valid = true
  if (!form.email) { errors.email = 'Email is required'; valid = false }
  else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email)) { errors.email = 'Invalid email format'; valid = false }
  if (!form.password) { errors.password = 'Password is required'; valid = false }
  return valid
}

async function handleLogin() {
  if (!validate()) return
  loading.value = true
  errorMsg.value = ''
  try {
    const data = await authStore.login(form.email, form.password)
    const role = data.user.role
    if (role === 'admin') router.push('/admin/dashboard')
    else if (role === 'company') router.push('/company/dashboard')
    else router.push('/student/dashboard')
  } catch (err) {
    errorMsg.value = err.response?.data?.error || 'Login failed. Please try again.'
  } finally {
    loading.value = false
  }
}
</script>
