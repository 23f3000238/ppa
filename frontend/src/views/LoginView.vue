<template>
  <div class="min-vh-100 d-flex align-items-center" style="background: linear-gradient(135deg, #1e3a5f 0%, #2d6a9f 50%, #4a9fd5 100%);">
    <div class="container">
      <div class="row justify-content-center">
        <div class="col-md-5">
          <div class="text-center mb-4">
            <div class="bg-white rounded-circle d-inline-flex align-items-center justify-content-center mb-3" style="width:70px;height:70px">
              <i class="bi bi-briefcase-fill text-primary" style="font-size:2rem"></i>
            </div>
            <h2 class="text-white fw-bold">Placement Portal</h2>
            <p class="text-white-50">Campus Recruitment Management System</p>
          </div>
          <div class="card shadow-lg p-4">
            <h5 class="card-title mb-4 fw-bold text-center">Sign In</h5>
            <div v-if="error" class="alert alert-danger alert-dismissible">
              {{ error }}<button type="button" class="btn-close" @click="error=''"></button>
            </div>
            <div class="mb-3">
              <label class="form-label fw-medium">Email Address</label>
              <div class="input-group">
                <span class="input-group-text"><i class="bi bi-envelope"></i></span>
                <input v-model="email" type="email" class="form-control" placeholder="you@example.com" required />
              </div>
            </div>
            <div class="mb-4">
              <label class="form-label fw-medium">Password</label>
              <div class="input-group">
                <span class="input-group-text"><i class="bi bi-lock"></i></span>
                <input v-model="password" :type="showPass ? 'text' : 'password'" class="form-control" placeholder="••••••••" required />
                <button class="btn btn-outline-secondary" type="button" @click="showPass = !showPass">
                  <i :class="showPass ? 'bi bi-eye-slash' : 'bi bi-eye'"></i>
                </button>
              </div>
            </div>
            <button class="btn btn-primary w-100 py-2 fw-bold" @click="handleLogin" :disabled="loading">
              <span v-if="loading" class="spinner-border spinner-border-sm me-2"></span>
              {{ loading ? 'Signing in...' : 'Sign In' }}
            </button>
            <hr class="my-4">
            <div class="text-center">
              <p class="mb-2 text-muted small">New to the platform?</p>
              <router-link to="/register/student" class="btn btn-outline-success btn-sm me-2">
                <i class="bi bi-mortarboard me-1"></i>Student Register
              </router-link>
              <router-link to="/register/company" class="btn btn-outline-primary btn-sm">
                <i class="bi bi-building me-1"></i>Company Register
              </router-link>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../store/auth'

const router = useRouter()
const auth = useAuthStore()
const email = ref('')
const password = ref('')
const error = ref('')
const loading = ref(false)
const showPass = ref(false)

async function handleLogin() {
  if (!email.value || !password.value) { error.value = 'Please fill in all fields'; return }
  loading.value = true
  error.value = ''
  try {
    const data = await auth.login(email.value, password.value)
    router.push(`/${data.user.role}/dashboard`)
  } catch (e) {
    error.value = e.response?.data?.message || 'Login failed. Please try again.'
  } finally {
    loading.value = false
  }
}
</script>
