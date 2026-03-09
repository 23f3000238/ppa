<template>
  <div class="container py-4">
    <div class="row justify-content-center">
      <div class="col-md-8">
        <div class="card p-4 mb-3">
          <h4 class="fw-bold mb-4"><i class="bi bi-person me-2 text-primary"></i>My Profile</h4>
          <div v-if="success" class="alert alert-success">{{ success }}</div>
          <div v-if="error" class="alert alert-danger">{{ error }}</div>
          <div class="row g-3">
            <div class="col-md-6"><label class="form-label fw-medium">Full Name</label>
              <input v-model="form.name" class="form-control" /></div>
            <div class="col-md-6"><label class="form-label">Phone</label>
              <input v-model="form.phone" class="form-control" /></div>
            <div class="col-md-4"><label class="form-label">Branch</label>
              <select v-model="form.branch" class="form-select">
                <option>Computer Science</option><option>Information Technology</option>
                <option>Electronics</option><option>Mechanical</option><option>Civil</option><option>Electrical</option>
              </select></div>
            <div class="col-md-4"><label class="form-label">Year</label>
              <select v-model="form.year" class="form-select">
                <option :value="1">1st Year</option><option :value="2">2nd Year</option>
                <option :value="3">3rd Year</option><option :value="4">4th Year</option>
              </select></div>
            <div class="col-md-4"><label class="form-label">CGPA</label>
              <input v-model.number="form.cgpa" type="number" step="0.01" min="0" max="10" class="form-control" /></div>
            <div class="col-12"><label class="form-label">Skills</label>
              <input v-model="form.skills" class="form-control" placeholder="Python, Java, Machine Learning, React" />
              <small class="text-muted">Comma-separated</small></div>
            <div class="col-12"><label class="form-label">Experience</label>
              <textarea v-model="form.experience" class="form-control" rows="3" placeholder="Internships, projects, achievements..."></textarea></div>
            <div class="col-12"><label class="form-label">Bio</label>
              <textarea v-model="form.bio" class="form-control" rows="2" placeholder="Short bio about yourself..."></textarea></div>
          </div>
          <button class="btn btn-primary mt-4" @click="save" :disabled="loading">
            <span v-if="loading" class="spinner-border spinner-border-sm me-2"></span>Save Changes
          </button>
        </div>

        <div class="card p-4">
          <h5 class="fw-bold mb-3"><i class="bi bi-file-pdf me-2 text-danger"></i>Resume</h5>
          <div v-if="hasResume" class="alert alert-success py-2 mb-3">
            <i class="bi bi-check-circle me-2"></i>Resume uploaded
          </div>
          <div class="input-group">
            <input type="file" class="form-control" accept=".pdf" ref="fileInput" @change="handleFile" />
            <button class="btn btn-outline-danger" @click="uploadResume" :disabled="!selectedFile || uploading">
              <span v-if="uploading" class="spinner-border spinner-border-sm me-1"></span>
              {{ uploading ? 'Uploading...' : 'Upload PDF' }}
            </button>
          </div>
          <small class="text-muted">Only PDF files, max 5MB</small>
          <div v-if="resumeMsg" class="alert alert-success mt-2 py-1">{{ resumeMsg }}</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../../utils/api'

const form = ref({ name:'', phone:'', branch:'', year:4, cgpa:0, skills:'', experience:'', bio:'' })
const loading = ref(false)
const success = ref('')
const error = ref('')
const hasResume = ref(false)
const selectedFile = ref(null)
const uploading = ref(false)
const resumeMsg = ref('')
const fileInput = ref(null)

onMounted(async () => {
  try {
    const res = await api.get('/student/profile')
    Object.assign(form.value, res.data.student)
    hasResume.value = res.data.student.has_resume
  } catch(e) { console.error(e) }
})

async function save() {
  loading.value = true; success.value = ''; error.value = ''
  try { await api.put('/student/profile', form.value); success.value = 'Profile updated!' }
  catch(e) { error.value = e.response?.data?.message || 'Update failed' }
  finally { loading.value = false }
}

function handleFile(e) { selectedFile.value = e.target.files[0] }

async function uploadResume() {
  if (!selectedFile.value) return
  uploading.value = true
  const fd = new FormData()
  fd.append('resume', selectedFile.value)
  try {
    await api.post('/student/profile/resume', fd, { headers: { 'Content-Type': 'multipart/form-data' } })
    hasResume.value = true
    resumeMsg.value = 'Resume uploaded successfully!'
    setTimeout(() => resumeMsg.value = '', 3000)
    selectedFile.value = null
    if (fileInput.value) fileInput.value.value = ''
  } catch(e) { error.value = e.response?.data?.message || 'Upload failed' }
  finally { uploading.value = false }
}
</script>
