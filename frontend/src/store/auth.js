import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '../utils/api'

export const useAuthStore = defineStore('auth', () => {
  const token = ref(localStorage.getItem('token') || null)
  const user = ref(JSON.parse(localStorage.getItem('user') || 'null'))
  const profile = ref(JSON.parse(localStorage.getItem('profile') || 'null'))

  const isLoggedIn = computed(() => !!token.value)
  const role = computed(() => user.value?.role || null)
  const isAdmin = computed(() => role.value === 'admin')
  const isCompany = computed(() => role.value === 'company')
  const isStudent = computed(() => role.value === 'student')

  async function login(email, password) {
    const res = await api.post('/auth/login', { email, password })
    token.value = res.data.token
    user.value = res.data.user
    profile.value = res.data.profile
    localStorage.setItem('token', token.value)
    localStorage.setItem('user', JSON.stringify(user.value))
    localStorage.setItem('profile', JSON.stringify(profile.value))
    return res.data
  }

  function logout() {
    token.value = null
    user.value = null
    profile.value = null
    localStorage.removeItem('token')
    localStorage.removeItem('user')
    localStorage.removeItem('profile')
  }

  async function refreshProfile() {
    try {
      const res = await api.get('/auth/me')
      user.value = res.data.user
      profile.value = res.data.profile
      localStorage.setItem('user', JSON.stringify(user.value))
      localStorage.setItem('profile', JSON.stringify(profile.value))
    } catch (e) {
      logout()
    }
  }

  return { token, user, profile, isLoggedIn, role, isAdmin, isCompany, isStudent, login, logout, refreshProfile }
})
