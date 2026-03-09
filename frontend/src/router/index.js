import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../store/auth'

const routes = [
  { path: '/', redirect: '/login' },
  { path: '/login', component: () => import('../views/LoginView.vue'), meta: { guest: true } },
  { path: '/register/student', component: () => import('../views/RegisterStudentView.vue'), meta: { guest: true } },
  { path: '/register/company', component: () => import('../views/RegisterCompanyView.vue'), meta: { guest: true } },

  // Admin routes
  { path: '/admin', redirect: '/admin/dashboard', meta: { requiresAuth: true, role: 'admin' } },
  { path: '/admin/dashboard', component: () => import('../views/admin/DashboardView.vue'), meta: { requiresAuth: true, role: 'admin' } },
  { path: '/admin/companies', component: () => import('../views/admin/CompaniesView.vue'), meta: { requiresAuth: true, role: 'admin' } },
  { path: '/admin/students', component: () => import('../views/admin/StudentsView.vue'), meta: { requiresAuth: true, role: 'admin' } },
  { path: '/admin/drives', component: () => import('../views/admin/DrivesView.vue'), meta: { requiresAuth: true, role: 'admin' } },
  { path: '/admin/applications', component: () => import('../views/admin/ApplicationsView.vue'), meta: { requiresAuth: true, role: 'admin' } },

  // Company routes
  { path: '/company', redirect: '/company/dashboard', meta: { requiresAuth: true, role: 'company' } },
  { path: '/company/dashboard', component: () => import('../views/company/DashboardView.vue'), meta: { requiresAuth: true, role: 'company' } },
  { path: '/company/drives', component: () => import('../views/company/DrivesView.vue'), meta: { requiresAuth: true, role: 'company' } },
  { path: '/company/drives/new', component: () => import('../views/company/CreateDriveView.vue'), meta: { requiresAuth: true, role: 'company' } },
  { path: '/company/drives/:id', component: () => import('../views/company/DriveDetailView.vue'), meta: { requiresAuth: true, role: 'company' } },
  { path: '/company/profile', component: () => import('../views/company/ProfileView.vue'), meta: { requiresAuth: true, role: 'company' } },

  // Student routes
  { path: '/student', redirect: '/student/dashboard', meta: { requiresAuth: true, role: 'student' } },
  { path: '/student/dashboard', component: () => import('../views/student/DashboardView.vue'), meta: { requiresAuth: true, role: 'student' } },
  { path: '/student/drives', component: () => import('../views/student/DrivesView.vue'), meta: { requiresAuth: true, role: 'student' } },
  { path: '/student/drives/:id', component: () => import('../views/student/DriveDetailView.vue'), meta: { requiresAuth: true, role: 'student' } },
  { path: '/student/applications', component: () => import('../views/student/ApplicationsView.vue'), meta: { requiresAuth: true, role: 'student' } },
  { path: '/student/profile', component: () => import('../views/student/ProfileView.vue'), meta: { requiresAuth: true, role: 'student' } },

  { path: '/:pathMatch(.*)*', redirect: '/login' }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const auth = useAuthStore()

  if (to.meta.requiresAuth && !auth.isLoggedIn) {
    return next('/login')
  }
  if (to.meta.guest && auth.isLoggedIn) {
    return next(`/${auth.role}/dashboard`)
  }
  if (to.meta.role && auth.role !== to.meta.role) {
    return next(`/${auth.role}/dashboard`)
  }
  next()
})

export default router
