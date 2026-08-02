<template>
  <div>
    <h2>Admin Dashboard</h2>
    <div class="row gy-3">
      <div class="col-md-3" v-for="item in stats" :key="item.label">
        <div class="card shadow-sm p-3">
          <div class="card-body">
            <h5>{{ item.label }}</h5>
            <p class="display-6 mb-0">{{ item.value }}</p>
          </div>
        </div>
      </div>
    </div>

    <!-- Success/Error Messages -->
    <div v-if="message" class="alert alert-success alert-dismissible fade show mt-3" role="alert">
      {{ message }}
      <button type="button" class="btn-close" @click="message = null"></button>
    </div>
    <div v-if="error" class="alert alert-danger alert-dismissible fade show mt-3" role="alert">
      {{ error }}
      <button type="button" class="btn-close" @click="error = null"></button>
    </div>

    <div class="row gy-4 mt-4">
      <div class="col-lg-6">
        <div class="card shadow-sm">
          <div class="card-body">
            <h4>Create New Trek</h4>
            <form @submit.prevent="submitTrek">
              <div class="row g-3">
                <div class="col-md-6">
                  <label class="form-label">Name</label>
                  <input v-model="newTrek.name" class="form-control" required />
                </div>
                <div class="col-md-6">
                  <label class="form-label">Location</label>
                  <input v-model="newTrek.location" class="form-control" required />
                </div>
                <div class="col-md-4">
                  <label class="form-label">Difficulty</label>
                  <select v-model="newTrek.difficulty" class="form-select">
                    <option>Easy</option>
                    <option>Moderate</option>
                    <option>Hard</option>
                  </select>
                </div>
                <div class="col-md-4">
                  <label class="form-label">Duration</label>
                  <input v-model.number="newTrek.duration_days" type="number" class="form-control" min="1" required />
                </div>
                <div class="col-md-4">
                  <label class="form-label">Slots</label>
                  <input v-model.number="newTrek.available_slots" type="number" class="form-control" min="0" required />
                </div>
                <div class="col-12">
                  <label class="form-label">Start Date</label>
                  <input v-model="newTrek.start_date" type="date" class="form-control" />
                </div>
                <div class="col-12">
                  <label class="form-label">End Date</label>
                  <input v-model="newTrek.end_date" type="date" class="form-control" />
                </div>
                <div class="col-12">
                  <label class="form-label">Description</label>
                  <textarea v-model="newTrek.description" class="form-control"></textarea>
                </div>
                <div class="col-12">
                  <button class="btn btn-primary">Create Trek</button>
                </div>
              </div>
            </form>
          </div>
        </div>
      </div>

      <div class="col-lg-6">
        <div class="card shadow-sm mb-4">
          <div class="card-body">
            <h4>Add Trek Staff</h4>
            <form @submit.prevent="submitStaff">
              <div class="row g-3">
                <div class="col-md-6">
                  <label class="form-label">Name</label>
                  <input v-model="newStaff.name" class="form-control" required />
                </div>
                <div class="col-md-6">
                  <label class="form-label">Email</label>
                  <input v-model="newStaff.email" type="email" class="form-control" required />
                </div>
                <div class="col-md-6">
                  <label class="form-label">Phone</label>
                  <input v-model="newStaff.phone" class="form-control" />
                </div>
                <div class="col-md-6">
                  <label class="form-label">Password</label>
                  <input v-model="newStaff.password" type="password" class="form-control" required />
                </div>
                <div class="col-12">
                  <button class="btn btn-success">Add Staff</button>
                </div>
              </div>
            </form>
          </div>
        </div>

        <div class="card shadow-sm">
          <div class="card-body">
            <h4>Staff Management</h4>
            <div v-if="staff.length === 0" class="alert alert-info">No staff added yet.</div>
            <div v-else class="table-responsive">
              <table class="table table-striped table-hover">
                <thead class="table-dark">
                  <tr>
                    <th>Name</th>
                    <th>Email</th>
                    <th>Phone</th>
                    <th>Status</th>
                    <th>Actions</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="member in staff" :key="member.id">
                    <td>{{ member.name }}</td>
                    <td>{{ member.email }}</td>
                    <td>{{ member.phone || '-' }}</td>
                    <td>
                      <span v-if="member.status === 'active'" class="badge bg-success">Active</span>
                      <span v-else class="badge bg-danger">{{ member.status }}</span>
                    </td>
                    <td>
                      <select :value="member.status" @change="changeStaffStatus(member.id, $event)" class="form-select form-select-sm">
                        <option value="active">Active</option>
                        <option value="inactive">Inactive</option>
                        <option value="blacklisted">Blacklisted</option>
                      </select>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- TREKS MANAGEMENT -->
    <div class="mt-4">
      <h4>Available Treks</h4>
      <div v-if="treks.length === 0" class="alert alert-info">No treks found yet.</div>
      <div class="row row-cols-1 row-cols-md-2 g-3">
        <div class="col" v-for="trek in treks" :key="trek.id">
          <div class="card h-100">
            <div class="card-body">
              <h5 class="card-title">{{ trek.name }}</h5>
              <p class="card-text">{{ trek.location }} • {{ trek.difficulty }} • {{ trek.status }}</p>
              <p class="small">Slots: {{ trek.available_slots }} • Duration: {{ trek.duration_days }} day(s)</p>
              <div class="d-flex gap-2">
                <button class="btn btn-sm btn-warning" @click="editTrek(trek)">Edit</button>
                <button class="btn btn-sm btn-danger" @click="deleteTrek(trek.id)">Delete</button>
                <button class="btn btn-sm btn-info" @click="showAssignStaff(trek)">Assign Staff</button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- EDIT TREK MODAL -->
    <div v-if="editingTrek" class="position-fixed top-0 start-0 w-100 h-100 d-flex align-items-center justify-content-center" style="background: rgba(0,0,0,0.5); z-index: 999;">
      <div class="card w-75">
        <div class="card-body">
          <h4 class="card-title mb-3">Edit Trek</h4>
          <form @submit.prevent="updateTrek">
            <div class="row g-3">
              <div class="col-md-6">
                <label class="form-label">Name</label>
                <input v-model="editingTrek.name" class="form-control" required />
              </div>
              <div class="col-md-6">
                <label class="form-label">Location</label>
                <input v-model="editingTrek.location" class="form-control" required />
              </div>
              <div class="col-md-4">
                <label class="form-label">Difficulty</label>
                <select v-model="editingTrek.difficulty" class="form-select">
                  <option>Easy</option>
                  <option>Moderate</option>
                  <option>Hard</option>
                </select>
              </div>
              <div class="col-md-4">
                <label class="form-label">Duration</label>
                <input v-model.number="editingTrek.duration_days" type="number" class="form-control" min="1" required />
              </div>
              <div class="col-md-4">
                <label class="form-label">Slots</label>
                <input v-model.number="editingTrek.available_slots" type="number" class="form-control" min="0" required />
              </div>
              <div class="col-12">
                <label class="form-label">Status</label>
                <select v-model="editingTrek.status" class="form-select">
                  <option>Pending</option>
                  <option>Approved</option>
                  <option>Open</option>
                  <option>Closed</option>
                  <option>Completed</option>
                </select>
              </div>
              <div class="col-12">
                <label class="form-label">Start Date</label>
                <input v-model="editingTrek.start_date" type="date" class="form-control" />
              </div>
              <div class="col-12">
                <label class="form-label">End Date</label>
                <input v-model="editingTrek.end_date" type="date" class="form-control" />
              </div>
              <div class="col-12">
                <label class="form-label">Description</label>
                <textarea v-model="editingTrek.description" class="form-control"></textarea>
              </div>
              <div class="col-12 d-flex gap-2">
                <button type="submit" class="btn btn-primary">Save Changes</button>
                <button type="button" class="btn btn-secondary" @click="editingTrek = null">Cancel</button>
              </div>
            </div>
          </form>
        </div>
      </div>
    </div>

    <!-- ASSIGN STAFF MODAL -->
    <div v-if="assigningTrek" class="position-fixed top-0 start-0 w-100 h-100 d-flex align-items-center justify-content-center" style="background: rgba(0,0,0,0.5); z-index: 999;">
      <div class="card" style="width: 400px;">
        <div class="card-body">
          <h4 class="card-title mb-3">Assign Staff to {{ assigningTrek.name }}</h4>
          <div class="mb-3">
            <label class="form-label">Select Staff Member</label>
            <select v-model="selectedStaffId" class="form-select">
              <option value="">-- Choose Staff --</option>
              <option v-for="member in activeStaff" :key="member.id" :value="member.id">
                {{ member.name }} ({{ member.email }})
              </option>
            </select>
          </div>
          <div class="d-flex gap-2">
            <button class="btn btn-success" @click="assignStaffToTrek" :disabled="!selectedStaffId">Assign</button>
            <button class="btn btn-secondary" @click="assigningTrek = null">Cancel</button>
          </div>
        </div>
      </div>
    </div>

    <!-- BOOKINGS -->
    <div class="mt-4">
      <h4>All Bookings</h4>
      <div v-if="bookings.length === 0" class="alert alert-info">No bookings yet.</div>
      <div v-else class="table-responsive">
        <table class="table table-striped table-hover">
          <thead class="table-dark">
            <tr>
              <th>ID</th>
              <th>User</th>
              <th>Trek</th>
              <th>Location</th>
              <th>Status</th>
              <th>Payment</th>
              <th>Booked On</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="booking in bookings" :key="booking.id">
              <td>{{ booking.id }}</td>
              <td>{{ booking.user?.name || booking.user_id }}</td>
              <td>{{ booking.trek?.name || booking.trek_id }}</td>
              <td>{{ booking.trek?.location || '-' }}</td>
              <td>
                <span class="badge bg-primary">{{ booking.status }}</span>
              </td>
              <td>{{ booking.payment_status }}</td>
              <td>{{ formatDate(booking.booking_date) }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- USER MANAGEMENT -->
    <div class="mt-4">
      <h4>User Management</h4>
      <div class="card shadow-sm mb-4">
        <div class="card-body">
          <div class="row g-2 mb-3">
            <div class="col-md-8">
              <input v-model="userSearch" type="text" class="form-control" placeholder="Search users by name or email..." />
            </div>
            <div class="col-md-4">
              <button class="btn btn-primary w-100" @click="searchUsers">Search</button>
            </div>
          </div>
        </div>
      </div>

      <div v-if="filteredUsers.length === 0" class="alert alert-info">No users found.</div>
      <div v-else class="table-responsive">
        <table class="table table-striped table-hover">
          <thead class="table-dark">
            <tr>
              <th>Name</th>
              <th>Email</th>
              <th>Phone</th>
              <th>Status</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="user in filteredUsers" :key="user.id">
              <td>{{ user.name }}</td>
              <td>{{ user.email }}</td>
              <td>{{ user.phone || '-' }}</td>
              <td>
                <span v-if="user.status === 'active'" class="badge bg-success">Active</span>
                <span v-else class="badge bg-danger">{{ user.status }}</span>
              </td>
              <td>
                <select :value="user.status" @change="changeUserStatus(user.id, $event)" class="form-select form-select-sm">
                  <option value="active">Active</option>
                  <option value="inactive">Inactive</option>
                  <option value="blacklisted">Blacklisted</option>
                </select>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      stats: [],
      treks: [],
      staff: [],
      users: [],
      bookings: [],
      filteredUsers: [],
      message: null,
      error: null,
      editingTrek: null,
      assigningTrek: null,
      selectedStaffId: null,
      userSearch: '',
      newTrek: {
        name: '',
        location: '',
        difficulty: 'Easy',
        duration_days: 1,
        available_slots: 0,
        start_date: '',
        end_date: '',
        description: '',
      },
      newStaff: {
        name: '',
        email: '',
        phone: '',
        password: '',
      },
    }
  },
  computed: {
    activeStaff() {
      return this.staff.filter((member) => member.status === 'active')
    },
  },
  methods: {
    loadDashboard() {
      this.$axios.get('/api/admin/dashboard').then((response) => {
        this.stats = [
          { label: 'Total Treks', value: response.data.total_treks },
          { label: 'Total Users', value: response.data.total_users },
          { label: 'Total Staff', value: response.data.total_staff },
          { label: 'Total Bookings', value: response.data.total_bookings },
        ]
      })
      this.$axios.get('/api/admin/treks').then((response) => {
        this.treks = response.data
      })
      this.$axios.get('/api/admin/staff').then((response) => {
        this.staff = response.data
      })
      this.$axios.get('/api/admin/users').then((response) => {
        this.users = response.data
        if (!this.userSearch.trim()) {
          this.filteredUsers = response.data
        } else {
          this.searchUsers()
        }
      })
      this.$axios.get('/api/admin/bookings').then((response) => {
        this.bookings = response.data
      })
    },

    submitTrek() {
      this.error = null
      this.message = null
      this.$axios.post('/api/admin/treks', this.newTrek).then(() => {
        this.message = 'Trek created successfully!'
        this.loadDashboard()
        Object.assign(this.newTrek, {
          name: '', location: '', difficulty: 'Easy', duration_days: 1,
          available_slots: 0, start_date: '', end_date: '', description: '',
        })
      }).catch((err) => {
        this.error = err.response?.data?.error || 'Failed to create trek'
      })
    },

    editTrek(trek) {
      this.editingTrek = JSON.parse(JSON.stringify(trek))
    },

    updateTrek() {
      this.error = null
      this.message = null
      const trekId = this.editingTrek.id
      this.$axios.patch(`/api/admin/treks/${trekId}`, this.editingTrek).then(() => {
        this.message = 'Trek updated successfully!'
        this.editingTrek = null
        this.loadDashboard()
      }).catch((err) => {
        this.error = err.response?.data?.error || 'Failed to update trek'
      })
    },

    deleteTrek(trekId) {
      if (!confirm('Are you sure you want to delete this trek?')) return
      this.error = null
      this.message = null
      this.$axios.delete(`/api/admin/treks/${trekId}`).then(() => {
        this.message = 'Trek deleted successfully!'
        this.loadDashboard()
      }).catch((err) => {
        this.error = err.response?.data?.error || 'Failed to delete trek'
      })
    },

    submitStaff() {
      this.error = null
      this.message = null
      this.$axios.post('/api/admin/staff', this.newStaff).then(() => {
        this.message = 'Staff member added successfully!'
        this.loadDashboard()
        Object.assign(this.newStaff, { name: '', email: '', phone: '', password: '' })
      }).catch((err) => {
        this.error = err.response?.data?.error || 'Failed to add staff'
      })
    },

    showAssignStaff(trek) {
      this.assigningTrek = trek
      this.selectedStaffId = trek.assigned_staff_id || null
    },

    assignStaffToTrek() {
      this.error = null
      this.message = null
      this.$axios.patch(`/api/admin/treks/${this.assigningTrek.id}/assign`, {
        staff_id: this.selectedStaffId
      }).then(() => {
        this.message = 'Staff assigned successfully!'
        this.assigningTrek = null
        this.selectedStaffId = null
        this.loadDashboard()
      }).catch((err) => {
        this.error = err.response?.data?.error || 'Failed to assign staff'
      })
    },

    searchUsers() {
      this.error = null
      this.message = null
      if (!this.userSearch.trim()) {
        this.filteredUsers = this.users
        return
      }
      const search = this.userSearch.toLowerCase()
      this.filteredUsers = this.users.filter(user =>
        user.name.toLowerCase().includes(search) ||
        user.email.toLowerCase().includes(search)
      )
    },

    changeUserStatus(userId, event) {
      const status = event.target.value
      this.error = null
      this.message = null
      this.$axios.patch(`/api/admin/users/${userId}/status`, { status }).then(() => {
        this.message = `User status changed to ${status}!`
        this.loadDashboard()
      }).catch((err) => {
        this.error = err.response?.data?.error || 'Failed to update user status'
      })
    },

    changeStaffStatus(staffId, event) {
      const status = event.target.value
      this.error = null
      this.message = null
      this.$axios.patch(`/api/admin/staff/${staffId}/status`, { status }).then(() => {
        this.message = `Staff status changed to ${status}!`
        this.loadDashboard()
      }).catch((err) => {
        this.error = err.response?.data?.error || 'Failed to update staff status'
      })
    },

    formatDate(value) {
      if (!value) return '-'
      return new Date(value).toLocaleString()
    },
  },

  mounted() {
    this.loadDashboard()
  },
}
</script>
