<template>
  <div>
    <div class="mb-4">
      <h4 class="fw-bold mb-0">Placement Statistics</h4>
      <p class="text-muted small mb-0">Analytics overview</p>
    </div>

    <div v-if="loading" class="text-center py-5"><div class="spinner-border text-primary"></div></div>

    <div v-else class="row g-4">
      <div class="col-md-6">
        <div class="card border-0 shadow-sm rounded-3 p-4">
          <h6 class="fw-bold mb-3">Applications by Status</h6>
          <canvas ref="statusChart" height="200"></canvas>
        </div>
      </div>
      <div class="col-md-6">
        <div class="card border-0 shadow-sm rounded-3 p-4">
          <h6 class="fw-bold mb-3">Top Companies by Drives</h6>
          <canvas ref="companyChart" height="200"></canvas>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'
import api from '@/utils/api'

const loading = ref(true)
const statusChart = ref(null)
const companyChart = ref(null)

async function loadCharts() {
  const { Chart, registerables } = await import('chart.js')
  Chart.register(...registerables)

  try {
    const res = await api.get('/admin/stats')
    const { applications_by_status, top_companies_by_drives } = res.data
    loading.value = false
    await nextTick()

    // Status chart
    new Chart(statusChart.value, {
      type: 'doughnut',
      data: {
        labels: Object.keys(applications_by_status),
        datasets: [{
          data: Object.values(applications_by_status),
          backgroundColor: ['#6c757d', '#0dcaf0', '#ffc107', '#198754', '#dc3545'],
        }]
      },
      options: { plugins: { legend: { position: 'bottom' } } }
    })

    // Company chart
    new Chart(companyChart.value, {
      type: 'bar',
      data: {
        labels: top_companies_by_drives.map(c => c.company),
        datasets: [{
          label: 'Number of Drives',
          data: top_companies_by_drives.map(c => c.drives),
          backgroundColor: '#1a73e8',
          borderRadius: 6,
        }]
      },
      options: {
        plugins: { legend: { display: false } },
        scales: { y: { beginAtZero: true, ticks: { stepSize: 1 } } }
      }
    })
  } catch { loading.value = false }
}

onMounted(loadCharts)
</script>
