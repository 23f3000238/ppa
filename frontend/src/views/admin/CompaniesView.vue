<template>
  <div class="container py-4">
    <h3 class="fw-bold mb-4"><i class="bi bi-building me-2 text-primary"></i>Manage Companies</h3>

    <div class="card mb-3 p-3">
      <div class="row g-2">
        <div class="col-md-5">
          <div class="input-group">
            <span class="input-group-text"><i class="bi bi-search"></i></span>
            <input v-model="search" class="form-control" placeholder="Search by name or industry..." @input="fetchCompanies" />
          </div>
        </div>
        <div class="col-md-3">
          <select v-model="statusFilter" class="form-select" @change="fetchCompanies">
            <option value="">All Status</option>
            <option value="pending">Pending</option>
            <option value="approved">Approved</option>
            <option value="rejected">Rejected</option>
          </select>
        </div>
      </div>
    </div>

    <div v-if="loading" class="text-center py-5"><div class="spinner-border text-primary"></div></div>

    <div v-else class="card">
      <div class="table-responsive">
        <table class="table table-hover mb-0">
          <thead class="table-light">
            <tr><th>Company</th><th>Industry</th><th>HR Contact</th><th>Status</th><th>Registered</th><th>Actions</th></tr>
          </thead>
          <tbody>
            <tr v-for="c in companies" :key="c.id">
              <td>
                <div class="fw-medium">{{ c.name }}</div>
                <small class="text-muted">{{ c.email }}</small>
              </td>
              <td>{{ c.industry || '-' }}</td>
              <td>{{ c.hr_name || '-' }}<br><small class="text-muted">{{ c.hr_contact }}</small></td>
              <td>
                <span :class="statusBadge(c.approval_status)">{{ c.approval_status }}</span>
                <span v-if="c.is_blacklisted" class="badge bg-dark ms-1">Blacklisted</span>
                <span v-if="!c.is_active" class="badge bg-secondary ms-1">Inactive</span>
              </td>
              <td><small>{{ new Date(c.updated_at).toLocaleDateString() }}</small></td>
              <td>
                <div class="d-flex gap-1 flex-wrap">
                  <button v-if="c.approval_status === 'pending'" class="btn btn-success btn-sm" @click="action(c.id, 'approve')">Approve</button>
                  <button v-if="c.approval_status === 'pending'" class="btn btn-danger btn-sm" @click="action(c.id, 'reject')">Reject</button>
                  <button class="btn btn-outline-warning btn-sm" @click="action(c.id, 'blacklist')">
                    {{ c.is_blacklisted ? 'Unblacklist' : 'Blacklist' }}
                  </button>
                  <button class="btn btn-outline-secondary btn-sm" @click="action(c.id, 'deactivate')">
                    {{ c.is_active ? 'Deactivate' : 'Activate' }}
                  </button>
                </div>
              </td>
            </tr>
            <tr v-if="!companies.length"><td colspan="6" class="text-center py-4 text-muted">No companies found</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../../utils/api'

const companies = ref([])
const loading = ref(false)
const search = ref('')
const statusFilter = ref('')

const statusBadge = s => ({ 'badge': true, 'bg-warning text-dark': s==='pending', 'bg-success': s==='approved', 'bg-danger': s==='rejected' })

async function fetchCompanies() {
  loading.value = true
  try {
    const res = await api.get('/admin/companies', { params: { search: search.value, status: statusFilter.value, per_page: 50 } })
    companies.value = res.data.companies
  } catch(e) { console.error(e) }
  finally { loading.value = false }
}

async function action(id, type) {
  try {
    await api.put(`/admin/companies/${id}/${type}`)
    await fetchCompanies()
  } catch(e) { alert(e.response?.data?.message || 'Action failed') }
}

onMounted(fetchCompanies)
</script>
