<template>
  <div id="app">
    <NavBar v-if="auth.isLoggedIn" />
    <router-view />
  </div>
</template>

<script setup>
import NavBar from './components/shared/NavBar.vue'
import { useAuthStore } from './store/auth'
const auth = useAuthStore()
</script>

<style>
body {
  background-color: #f0f4f8;
  font-family: 'Segoe UI', sans-serif;
}
.card {
  border: none;
  border-radius: 12px;
  box-shadow: 0 2px 12px rgba(0,0,0,0.08);
}
.btn { border-radius: 8px; }
.badge { border-radius: 6px; }
</style>
