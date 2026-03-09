<template>
  <div class="d-flex">
    <aside class="app-sidebar" :class="{ open: sidebarOpen }">
      <div class="sidebar-brand d-flex align-items-center gap-2">
        <div class="bg-success rounded p-2">
          <i class="bi bi-building-fill text-white fs-5"></i>
        </div>
        <div>
          <div class="text-white fw-bold" style="font-size:0.95rem">{{ authStore.profile?.company_name || 'Company' }}</div>
          <div class="text-white-50" style="font-size:0.75rem">Recruitment Portal</div>
        </div>
      </div>
      <nav class="sidebar-nav mt-3">
        <RouterLink to="/company/dashboard" class="nav-link d-flex align-items-center" @click="closeSidebar">
          <i class="bi bi-speedometer2"></i> Dashboard
        </RouterLink>
        <RouterLink to="/company/profile" class="nav-link d-flex align-items-center" @click="closeSidebar">
          <i class="bi bi-person-badge"></i> Company Profile
        </RouterLink>
        <RouterLink to="/company/drives" class="nav-link d-flex align-items-center" @click="closeSidebar">
          <i class="bi bi-briefcase"></i> My Drives
        </RouterLink>
        <RouterLink to="/company/drives/new" class="nav-link d-flex align-items-center" @click="closeSidebar">
          <i class="bi bi-plus-circle"></i> Post New Drive
        </RouterLink>
      </nav>
      <div class="mt-auto p-3" style="position:absolute;bottom:0;left:0;right:0">
        <button class="btn btn-outline-light btn-sm w-100" @click="handleLogout">
          <i class="bi bi-box-arrow-right me-1"></i> Logout
        </button>
      </div>
    </aside>

    <div class="app-main flex-grow-1">
      <div class="app-topbar gap-3">
        <button class="btn btn-sm btn-light d-md-none" @click="sidebarOpen = !sidebarOpen">
          <i class="bi bi-list fs-5"></i>
        </button>
        <span class="fw-semibold text-secondary flex-grow-1">{{ pageTitle }}</span>
        <NotificationBell />
        <div class="d-flex align-items-center gap-2">
          <div class="bg-success rounded-circle text-white d-flex align-items-center justify-content-center" style="width:34px;height:34px;font-size:0.85rem">
            {{ authStore.user?.name?.[0]?.toUpperCase() }}
          </div>
          <span class="d-none d-sm-inline text-secondary" style="font-size:0.88rem">{{ authStore.user?.name }}</span>
        </div>
      </div>
      <div class="p-3 p-md-4">
        <RouterView />
      </div>
    </div>
    <div v-if="sidebarOpen" class="d-md-none position-fixed inset-0 bg-dark bg-opacity-50" style="z-index:999" @click="sidebarOpen = false"></div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '@/store/auth'
import NotificationBell from '@/components/NotificationBell.vue'

const authStore = useAuthStore()
const router = useRouter()
const route = useRoute()
const sidebarOpen = ref(false)

const pageTitle = computed(() => {
  const map = {
    '/company/dashboard': 'Dashboard',
    '/company/profile': 'Company Profile',
    '/company/drives': 'My Placement Drives',
    '/company/drives/new': 'Post New Drive',
  }
  return map[route.path] || 'Company Portal'
})

function closeSidebar() { sidebarOpen.value = false }
function handleLogout() { authStore.logout(); router.push('/login') }
</script>
