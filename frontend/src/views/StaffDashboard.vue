<template>
  <div>
    <h2>Staff Dashboard</h2>
    <div v-if="treks.length === 0" class="alert alert-info">No assigned treks yet.</div>
    <div class="row gy-4">
      <div class="col-md-6" v-for="trek in treks" :key="trek.id">
        <div class="card shadow-sm">
          <div class="card-body">
            <h5>{{ trek.name }}</h5>
            <p>{{ trek.location }} • {{ trek.difficulty }}</p>
            <p class="small mb-2">
              Slots: {{ trek.available_slots }} • Status: {{ trek.status }} •
              Registered: {{ trek.participant_count ?? 0 }}
            </p>
            <div class="mb-3">
              <label class="form-label">Update Slots</label>
              <input v-model.number="trek.available_slots" type="number" min="0" class="form-control" />
            </div>
            <div class="mb-3">
              <label class="form-label">Status</label>
              <select v-model="trek.status" class="form-select">
                <option>Open</option>
                <option>Closed</option>
                <option>Completed</option>
              </select>
            </div>
            <button class="btn btn-success btn-sm me-2" @click="saveTrek(trek)">Save</button>
            <button class="btn btn-outline-primary btn-sm" @click="showParticipants(trek.id)">Participants</button>
          </div>
        </div>
      </div>
    </div>

    <div v-if="participants.length > 0" class="mt-4">
      <div class="card shadow-sm">
        <div class="card-body">
          <h5>Participants for {{ selectedTrekName }}</h5>
          <ul class="list-group">
            <li v-for="participant in participants" :key="participant.id" class="list-group-item">
              {{ participant.name }} — {{ participant.email }}
            </li>
          </ul>
        </div>
      </div>
    </div>

    <div v-if="message" class="alert alert-success mt-4">{{ message }}</div>
    <div v-if="error" class="alert alert-danger mt-4">{{ error }}</div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      treks: [],
      participants: [],
      selectedTrekName: '',
      message: null,
      error: null,
    }
  },
  methods: {
    loadTreks() {
      this.$axios.get('/api/staff/treks').then((response) => {
        this.treks = response.data
      })
    },
    saveTrek(trek) {
      this.error = null
      this.message = null
      this.$axios
        .patch(`/api/staff/treks/${trek.id}`, {
          available_slots: trek.available_slots,
          status: trek.status,
        })
        .then((response) => {
          this.message = 'Trek updated successfully.'
          this.loadTreks()
        })
        .catch((err) => {
          this.error = err.response?.data?.error || 'Update failed.'
        })
    },
    showParticipants(trekId) {
      this.error = null
      this.message = null
      this.$axios
        .get(`/api/staff/treks/${trekId}/participants`)
        .then((response) => {
          this.participants = response.data
          const trek = this.treks.find((item) => item.id === trekId)
          this.selectedTrekName = trek?.name || ''
        })
        .catch((err) => {
          this.error = err.response?.data?.error || 'Unable to load participants.'
        })
    },
  },
  mounted() {
    this.loadTreks()
  },
}
</script>
