<template>
  <span class="badge badge-status" :class="badgeClass">{{ label }}</span>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({ status: String })

const badgeClass = computed(() => {
  const map = {
    applied: 'bg-secondary',
    shortlisted: 'bg-info text-dark',
    interview: 'bg-warning text-dark',
    selected: 'bg-success',
    rejected: 'bg-danger',
    approved: 'bg-success',
    pending: 'bg-warning text-dark',
    closed: 'bg-secondary',
    active: 'bg-success',
    'Full-time': 'bg-primary',
    Internship: 'bg-info text-dark',
  }
  return map[props.status] || 'bg-secondary'
})

const label = computed(() => {
  const map = { applied: 'Applied', shortlisted: 'Shortlisted', interview: 'Interview', selected: '✓ Selected', rejected: 'Rejected', approved: 'Approved', pending: 'Pending', closed: 'Closed' }
  return map[props.status] || props.status
})
</script>
