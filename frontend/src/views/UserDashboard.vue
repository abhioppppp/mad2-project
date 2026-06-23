<template>
  <div>
    <h2>User Dashboard</h2>

    <div class="card shadow-sm mb-4">
      <div class="card-body">
        <h5 class="card-title">Search Open Treks</h5>
        <div class="row g-3">
          <div class="col-md-3">
            <input v-model="filters.search" class="form-control" placeholder="Search" />
          </div>
          <div class="col-md-3">
            <select v-model="filters.difficulty" class="form-select">
              <option value="">Any difficulty</option>
              <option>Easy</option>
              <option>Moderate</option>
              <option>Hard</option>
            </select>
          </div>
          <div class="col-md-3">
            <input v-model="filters.location" class="form-control" placeholder="Location" />
          </div>
          <div class="col-md-2">
            <input v-model.number="filters.duration" type="number" min="1" class="form-control" placeholder="Days" />
          </div>
          <div class="col-md-1 d-grid">
            <button class="btn btn-primary" @click="loadData">Go</button>
          </div>
        </div>
      </div>
    </div>

    <div class="row gy-4">
      <div class="col-lg-8">
        <div class="card shadow-sm">
          <div class="card-body">
            <h5 class="card-title">Available Treks</h5>
            <div v-if="treks.length === 0" class="alert alert-info">No treks currently open.</div>
            <div v-for="trek in treks" :key="trek.id" class="mb-3 border rounded p-3">
              <h6>{{ trek.name }}</h6>
              <p class="mb-1">{{ trek.location }} • {{ trek.difficulty }} • {{ trek.duration_days }} day(s)</p>
              <p class="mb-1">Status: {{ trek.status }} • Slots: {{ trek.available_slots }}</p>
              <button class="btn btn-sm btn-primary" @click="bookTrek(trek.id)">Book Now</button>
            </div>
          </div>
        </div>
      </div>

      <div class="col-lg-4">
        <div class="card border-light shadow-sm mb-4" style="max-width: 100%;">
          <div class="card-body p-3">
            <div class="d-flex justify-content-between align-items-center mb-3">
              <h6 class="mb-0">Profile</h6>
              <button type="button" class="btn btn-sm btn-success" @click="updateProfile">Save</button>
            </div>
            <form @submit.prevent="updateProfile">
              <div class="mb-3">
                <label class="form-label small mb-1">Name</label>
                <input v-model="profile.name" class="form-control form-control-sm" required />
              </div>
              <div class="mb-3">
                <label class="form-label small mb-1">Phone</label>
                <input v-model="profile.phone" type="tel" class="form-control form-control-sm" />
              </div>
            </form>
            <div v-if="profileMessage" class="text-success small">{{ profileMessage }}</div>
            <div v-if="profileError" class="text-danger small">{{ profileError }}</div>
          </div>
        </div>

        <div class="card shadow-sm">
          <div class="card-body">
            <h5 class="card-title">My Bookings</h5>
            <div v-if="bookings.length === 0" class="alert alert-info">No bookings yet.</div>
            <div v-for="booking in bookings" :key="booking.id" class="mb-3 border rounded p-3">
              <h6>{{ booking.trek?.name || 'Trek' }}</h6>
              <p class="mb-1">Status: {{ booking.status }} • Payment: {{ booking.payment_status }}</p>
              <p class="mb-1">Location: {{ booking.trek?.location || '-' }}</p>
              <p class="mb-1">Booked: {{ booking.booking_date }}</p>
            </div>
            <button class="btn btn-outline-secondary btn-sm" @click="exportHistory">Export History</button>
          </div>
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
      bookings: [],
      profile: {
        name: '',
        phone: '',
      },
      profileMessage: null,
      profileError: null,
      message: null,
      error: null,
      filters: {
        search: '',
        difficulty: '',
        location: '',
        duration: '',
      },
    }
  },
  methods: {
    loadData() {
      this.message = null
      this.error = null
      const params = {}
      if (this.filters.search) params.search = this.filters.search
      if (this.filters.difficulty) params.difficulty = this.filters.difficulty
      if (this.filters.location) params.location = this.filters.location
      if (this.filters.duration) params.duration = this.filters.duration
      this.$axios.get('/api/user/treks', { params }).then((response) => {
        this.treks = response.data
      })
      this.$axios.get('/api/user/bookings').then((response) => {
        this.bookings = response.data
      })
      this.$axios.get('/api/auth/profile').then((response) => {
        this.profile.name = response.data.user.name || ''
        this.profile.phone = response.data.user.phone || ''
      })
    },
    bookTrek(trekId) {
      this.error = null
      this.message = null
      this.$axios
        .post('/api/user/bookings', { trek_id: trekId })
        .then(() => {
          this.message = 'Booking successful!'
          this.loadData()
        })
        .catch((err) => {
          this.error = err.response?.data?.error || 'Booking failed.'
        })
    },
    updateProfile() {
      this.profileError = null
      this.profileMessage = null
      this.$axios
        .patch('/api/user/profile', {
          name: this.profile.name,
          phone: this.profile.phone,
        })
        .then(() => {
          this.profileMessage = 'Saved to user.'
          this.loadData()
        })
        .catch((err) => {
          this.profileError = err.response?.data?.error || 'Save failed.'
        })
    },
    exportHistory() {
      this.error = null
      this.message = null
      this.$axios
        .post('/api/user/export', null, { responseType: 'blob' })
        .then((response) => {
          const url = window.URL.createObjectURL(new Blob([response.data]))
          const link = document.createElement('a')
          link.href = url
          link.setAttribute('download', 'booking_history.csv')
          document.body.appendChild(link)
          link.click()
          link.remove()
          this.message = 'Booking history downloaded.'
        })
        .catch((err) => {
          this.error = err.response?.data?.error || 'Export failed.'
        })
    },
  },
  mounted() {
    this.loadData()
  },
}
</script>
