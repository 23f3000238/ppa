<template>
  <div>
    <!-- Hero -->
    <div class="landing-hero">
      <div class="container text-white">
        <div class="row align-items-center gy-5">
          <div class="col-lg-6">
            <span class="badge bg-white bg-opacity-25 text-white mb-3 px-3 py-2">
              <i class="bi bi-mortarboard-fill me-1"></i> IITM BS Placement Cell
            </span>
            <h1 class="display-4 fw-bold mb-4">
              Your Career Journey Starts Here
            </h1>
            <p class="lead mb-5 text-white-75">
              Connect students with top companies. Manage placement drives, track applications, and streamline campus recruitment — all in one place.
            </p>
            <div class="d-flex gap-3 flex-wrap">
              <RouterLink to="/register" class="btn btn-light btn-lg px-4 fw-semibold">
                <i class="bi bi-person-plus me-2"></i>Get Started
              </RouterLink>
              <RouterLink to="/login" class="btn btn-outline-light btn-lg px-4">
                <i class="bi bi-box-arrow-in-right me-2"></i>Login
              </RouterLink>
            </div>
          </div>
          <div class="col-lg-6 text-center">
            <div class="row g-3">
              <div class="col-6" v-for="stat in stats" :key="stat.label">
                <div class="bg-white bg-opacity-10 rounded-3 p-4">
                  <div class="fs-2 fw-bold">{{ stat.value }}</div>
                  <div class="text-white-75 small">{{ stat.label }}</div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Features -->
    <div class="py-5 bg-white">
      <div class="container">
        <h2 class="text-center fw-bold mb-2">Everything You Need</h2>
        <p class="text-center text-muted mb-5">A comprehensive platform for all placement activities</p>
        <div class="row g-4">
          <div class="col-md-4" v-for="feature in features" :key="feature.title">
            <div class="text-center p-4">
              <div class="rounded-circle mx-auto mb-3 d-flex align-items-center justify-content-center"
                :class="feature.bg" style="width:64px;height:64px">
                <i :class="feature.icon + ' fs-3 ' + feature.color"></i>
              </div>
              <h5 class="fw-semibold">{{ feature.title }}</h5>
              <p class="text-muted small">{{ feature.desc }}</p>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Roles -->
    <div class="py-5 bg-light">
      <div class="container">
        <h2 class="text-center fw-bold mb-5">Who uses the Portal?</h2>
        <div class="row g-4">
          <div class="col-md-4" v-for="role in roles" :key="role.title">
            <div class="card border-0 shadow-sm h-100 rounded-3 overflow-hidden">
              <div class="p-4" :class="role.headerBg">
                <i :class="role.icon + ' fs-1 ' + role.iconColor"></i>
                <h4 class="fw-bold mt-2" :class="role.titleColor">{{ role.title }}</h4>
              </div>
              <div class="card-body">
                <ul class="list-unstyled mb-0">
                  <li v-for="f in role.features" :key="f" class="py-1">
                    <i class="bi bi-check2-circle text-success me-2"></i>{{ f }}
                  </li>
                </ul>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- CTA -->
    <div class="py-5 bg-primary text-white text-center">
      <div class="container">
        <h2 class="fw-bold mb-3">Ready to get placed?</h2>
        <p class="lead mb-4">Join hundreds of students who found their dream job through our portal.</p>
        <RouterLink to="/register" class="btn btn-light btn-lg px-5 fw-semibold">
          Register Now <i class="bi bi-arrow-right ms-2"></i>
        </RouterLink>
      </div>
    </div>

    <!-- Footer -->
    <footer class="bg-dark text-white py-4 text-center">
      <div class="container">
        <p class="mb-0 text-white-50 small">© {{ new Date().getFullYear() }} Placement Portal — IITM BS. Built with Flask &amp; Vue.js</p>
      </div>
    </footer>
  </div>
</template>

<script setup>
const stats = [
  { value: '500+', label: 'Students Placed' },
  { value: '100+', label: 'Companies' },
  { value: '50+', label: 'Drives/Year' },
  { value: '95%', label: 'Placement Rate' },
]

const features = [
  { title: 'Smart Matching', desc: 'Eligibility-based filtering ensures students only see relevant drives.', icon: 'bi bi-magic', bg: 'bg-primary bg-opacity-10', color: 'text-primary' },
  { title: 'Real-time Updates', desc: 'Application status updates and notifications keep everyone informed.', icon: 'bi bi-bell-fill', bg: 'bg-warning bg-opacity-10', color: 'text-warning' },
  { title: 'Automated Reports', desc: 'Monthly activity reports and daily reminders are sent automatically.', icon: 'bi bi-bar-chart-fill', bg: 'bg-success bg-opacity-10', color: 'text-success' },
  { title: 'Secure Access', desc: 'Role-based JWT authentication for Admin, Companies, and Students.', icon: 'bi bi-shield-lock-fill', bg: 'bg-danger bg-opacity-10', color: 'text-danger' },
  { title: 'CSV Exports', desc: 'Students can export their application history as CSV files.', icon: 'bi bi-file-earmark-spreadsheet', bg: 'bg-info bg-opacity-10', color: 'text-info' },
  { title: 'Admin Control', desc: 'Full control over companies, drives, and student accounts.', icon: 'bi bi-person-gear', bg: 'bg-secondary bg-opacity-10', color: 'text-secondary' },
]

const roles = [
  {
    title: 'Admin',
    icon: 'bi bi-person-gear',
    iconColor: 'text-white',
    headerBg: 'bg-primary text-white',
    titleColor: 'text-white',
    features: ['Approve company registrations', 'Approve placement drives', 'Manage all students & companies', 'View statistics & reports', 'Blacklist / deactivate users'],
  },
  {
    title: 'Company',
    icon: 'bi bi-building-fill',
    iconColor: 'text-white',
    headerBg: 'bg-success text-white',
    titleColor: 'text-white',
    features: ['Register company profile', 'Create placement drives', 'View & manage applications', 'Shortlist & select students', 'Schedule interviews'],
  },
  {
    title: 'Student',
    icon: 'bi bi-person-workspace',
    iconColor: 'text-white',
    headerBg: 'bg-info text-white',
    titleColor: 'text-white',
    features: ['Register & build profile', 'Browse approved drives', 'Apply with eligibility checks', 'Track application status', 'Export placement history'],
  },
]
</script>
