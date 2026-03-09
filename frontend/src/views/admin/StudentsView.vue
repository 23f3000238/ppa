<template>
  <div class="container py-4">
    <h3 class="fw-bold mb-4"><i class="bi bi-people me-2 text-primary"></i>Manage Students</h3>
    <div class="card mb-3 p-3">
      <div class="input-group" style="max-width:400px">
        <span class="input-group-text"><i class="bi bi-search"></i></span>
        <input v-model="search" class="form-control" placeholder="Search by name, roll or branch..." @input="fetchStudents" />
      </div>
    </div>
    <div v-if="loading" class="text-center py-5"><div class="spinner-border text-primary"></div></div>
    <div v-else class="card">
      <div class="table-responsive">
        <table class="table table-hover mb-0">
          <thead class="table-light">
            <tr><th>Student</th><th>Roll No</th><th>Branch / Year</th><th>CGPA</th><th>Status</th><th>Actions</th></tr>
          </thead>
          <tbody>
            <tr v-for="s in students" :key="s.id">
              <td>
                <div class="fw-medium">{{ s.name }}</div>
                <small class="text-muted">{{ s.email }}</small>
              </td>
              <td>{{ s.roll_number }}</td>
              <td>{{ s.branch }} / Year {{ s.year }}</td>
              <td><span class="badge bg-light text-dark">{{ s.cgpa }}</span></td>
              <td>
                <span v-if="s.is_blacklisted" class="badge bg-dark">Blacklisted</span>
                <span v-else-if="!s.is_active" class="badge bg-secondary">Inactive</span>
                <span v-else class="badge bg-success">Active</span>
              </td>
              <td>
                <div class="d-flex gap-1">
                  <button class="btn btn-outline-warning btn-sm" @click="action(s.id, 'blacklist')">
                    {{ s.is_blacklisted ? 'Unblacklist' : 'Blacklist' }}
                  </button>
                  <button class="btn btn-outline-secondary btn-sm" @click="action(s.id, 'deactivate')">
                    {{ s.is_active ? 'Deactivate' : 'Activate' }}
                  </button>
                </div>
              </td>
            </tr>
            <tr v-if="!students.length"><td colspan="6" class="text-center py-4 text-muted">No students found</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../../utils/api'

const students = ref([])
const loading = ref(false)
const search = ref('')

async function fetchStudents() {
  loading.value = true
  try {
    const res = await api.get('/admin/students', { params: { search: search.value, per_page: 100 } })
    students.value = res.data.students
  } catch(e) { console.error(e) }
  finally { loading.value = false }
}

async function action(id, type) {
  try {
    await api.put(`/admin/students/${id}/${type}`)
    await fetchStudents()
  } catch(e) { alert(e.response?.data?.message || 'Action failed') }
}
onMounted(fetchStudents)
</script>
