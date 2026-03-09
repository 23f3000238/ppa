<template>
  <div class="d-flex">
    <!-- Sidebar -->
    <aside class="app-sidebar" :class="{ open: sidebarOpen }">
      <div class="sidebar-brand d-flex align-items-center gap-2">
        <div class="bg-primary rounded p-2">
          <i class="bi bi-mortarboard-fill text-white fs-5"></i>
        </div>
        <div>
          <div class="text-white fw-bold" style="font-size:0.95rem">Placement Portal</div>
          <div class="text-white-50" style="font-size:0.75rem">Admin Panel</div>
        </div>
      </div>

      <nav class="sidebar-nav mt-3">
        <RouterLink to="/admin/dashboard" class="nav-link d-flex align-items-center" @click="closeSidebar">
          <i class="bi bi-speedometer2"></i> Dashboard
        </RouterLink>
        <RouterLink to="/admin/companies" class="nav-link d-flex align-items-center" @click="closeSidebar">
          <i class="bi bi-building"></i> Companies
          <span v-if="pendingCompanies" class="badge bg-warning text-dark ms-auto">{{ pendingCompanies }}</span>
        </RouterLink>
        <RouterLink to="/admin/students" class="nav-link d-flex align-items-center" @click="closeSidebar">
          <i class="bi bi-people"></i> Students
        </RouterLink>
        <RouterLink to="/admin/drives" class="nav-link d-flex align-items-center" @click="closeSidebar">
          <i class="bi bi-briefcase"></i> Placement Drives
          <span v-if="pendingDrives" class="badge bg-warning text-dark ms-auto">{{ pendingDrives }}</span>
        </RouterLink>
        <RouterLink to="/admin/applications" class="nav-link d-flex align-items-center" @click="closeSidebar">
          <i class="bi bi-file-earmark-text"></i> Applications
        </RouterLink>
        <RouterLink to="/admin/stats" class="nav-link d-flex align-items-center" @click="closeSidebar">
          <i class="bi bi-bar-chart-line"></i> Statistics
        </RouterLink>
      </nav>

      <div class="mt-auto p-3" style="position:absolute;bottom:0;left:0;right:0">
        <button class="btn btn-outline-light btn-sm w-100" @click="handleLogout">
          <i class="bi bi-box-arrow-right me-1"></i> Logout
        </button>
      </div>
    </aside>

    <!-- Main -->
    <div class="app-main flex-grow-1">
      <!-- Topbar -->
      <div class="app-topbar gap-3">
        <button class="btn btn-sm btn-light d-md-none" @click="sidebarOpen = !sidebarOpen">
          <i class="bi bi-list fs-5"></i>
        </button>
        <span class="fw-semibold text-secondary flex-grow-1">{{ pageTitle }}</span>
        <NotificationBell />
        <div class="d-flex align-items-center gap-2">
          <div class="bg-primary rounded-circle text-white d-flex align-items-center justify-content-center" style="width:34px;height:34px;font-size:0.85rem">
            {{ authStore.user?.name?.[0]?.toUpperCase() }}
          </div>
          <span class="d-none d-sm-inline text-secondary" style="font-size:0.88rem">{{ authStore.user?.name }}</span>
        </div>
      </div>

      <!-- Page content -->
      <div class="p-3 p-md-4">
        <RouterView />
      </div>
    </div>

    <!-- Sidebar overlay on mobile -->
    <div v-if="sidebarOpen" class="d-md-none position-fixed inset-0 bg-dark bg-opacity-50" style="z-index:999" @click="sidebarOpen = false"></div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '@/store/auth'
import NotificationBell from '@/components/NotificationBell.vue'
import api from '@/utils/api'

const authStore = useAuthStore()
const router = useRouter()
const route = useRoute()
const sidebarOpen = ref(false)
const pendingCompanies = ref(0)
const pendingDrives = ref(0)

const pageTitle = computed(() => {
  const map = {
    '/admin/dashboard': 'Dashboard',
    '/admin/companies': 'Companies',
    '/admin/students': 'Students',
    '/admin/drives': 'Placement Drives',
    '/admin/applications': 'Applications',
    '/admin/stats': 'Statistics',
  }
  return map[route.path] || 'Admin'
})

function closeSidebar() { sidebarOpen.value = false }

async function handleLogout() {
  authStore.logout()
  router.push('/login')
}

onMounted(async () => {
  try {
    const res = await api.get('/admin/dashboard')
    pendingCompanies.value = res.data.stats.pending_companies
    pendingDrives.value = res.data.stats.pending_drives
  } catch {}
})
</script>
