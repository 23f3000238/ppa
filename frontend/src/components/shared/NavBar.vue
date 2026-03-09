<template>
  <nav class="navbar navbar-expand-lg navbar-dark" style="background: linear-gradient(135deg, #1e3a5f, #2d6a9f);">
    <div class="container">
      <router-link class="navbar-brand fw-bold" :to="`/${auth.role}/dashboard`">
        <i class="bi bi-briefcase-fill me-2"></i>PlacementPortal
      </router-link>
      <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navMenu">
        <span class="navbar-toggler-icon"></span>
      </button>
      <div class="collapse navbar-collapse" id="navMenu">
        <ul class="navbar-nav me-auto">
          <!-- Admin nav -->
          <template v-if="auth.isAdmin">
            <li class="nav-item"><router-link class="nav-link" to="/admin/dashboard"><i class="bi bi-speedometer2 me-1"></i>Dashboard</router-link></li>
            <li class="nav-item"><router-link class="nav-link" to="/admin/companies"><i class="bi bi-building me-1"></i>Companies</router-link></li>
            <li class="nav-item"><router-link class="nav-link" to="/admin/students"><i class="bi bi-people me-1"></i>Students</router-link></li>
            <li class="nav-item"><router-link class="nav-link" to="/admin/drives"><i class="bi bi-briefcase me-1"></i>Drives</router-link></li>
            <li class="nav-item"><router-link class="nav-link" to="/admin/applications"><i class="bi bi-file-earmark-text me-1"></i>Applications</router-link></li>
          </template>
          <!-- Company nav -->
          <template v-if="auth.isCompany">
            <li class="nav-item"><router-link class="nav-link" to="/company/dashboard"><i class="bi bi-speedometer2 me-1"></i>Dashboard</router-link></li>
            <li class="nav-item"><router-link class="nav-link" to="/company/drives"><i class="bi bi-briefcase me-1"></i>My Drives</router-link></li>
            <li class="nav-item"><router-link class="nav-link" to="/company/profile"><i class="bi bi-building me-1"></i>Profile</router-link></li>
          </template>
          <!-- Student nav -->
          <template v-if="auth.isStudent">
            <li class="nav-item"><router-link class="nav-link" to="/student/dashboard"><i class="bi bi-speedometer2 me-1"></i>Dashboard</router-link></li>
            <li class="nav-item"><router-link class="nav-link" to="/student/drives"><i class="bi bi-briefcase me-1"></i>Browse Drives</router-link></li>
            <li class="nav-item"><router-link class="nav-link" to="/student/applications"><i class="bi bi-file-text me-1"></i>My Applications</router-link></li>
            <li class="nav-item"><router-link class="nav-link" to="/student/profile"><i class="bi bi-person me-1"></i>Profile</router-link></li>
          </template>
        </ul>
        <ul class="navbar-nav">
          <li class="nav-item dropdown">
            <a class="nav-link dropdown-toggle" href="#" data-bs-toggle="dropdown">
              <i class="bi bi-person-circle me-1"></i>{{ auth.user?.email }}
              <span class="badge bg-light text-dark ms-1 text-capitalize">{{ auth.role }}</span>
            </a>
            <ul class="dropdown-menu dropdown-menu-end">
              <li><a class="dropdown-item text-danger" href="#" @click.prevent="logout"><i class="bi bi-box-arrow-right me-2"></i>Logout</a></li>
            </ul>
          </li>
        </ul>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { useAuthStore } from '../../store/auth'
import { useRouter } from 'vue-router'
const auth = useAuthStore()
const router = useRouter()
function logout() { auth.logout(); router.push('/login') }
</script>
