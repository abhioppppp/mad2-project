<template>
  <div>
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark">
      <div class="container-fluid">
        <a class="navbar-brand" href="#/">TMA</a>
        <button
          class="navbar-toggler"
          type="button"
          data-bs-toggle="collapse"
          data-bs-target="#navbarNav"
          aria-controls="navbarNav"
          aria-expanded="false"
          aria-label="Toggle navigation"
        >
          <span class="navbar-toggler-icon"></span>
        </button>
        <div class="collapse navbar-collapse" id="navbarNav">
          <ul class="navbar-nav me-auto mb-2 mb-lg-0">
            <li class="nav-item">
              <router-link class="nav-link" to="/">Home</router-link>
            </li>
            <li class="nav-item" v-if="!user">
              <router-link class="nav-link" to="/login">Login</router-link>
            </li>
            <li class="nav-item" v-if="!user">
              <router-link class="nav-link" to="/register">Register</router-link>
            </li>
            <li class="nav-item" v-if="user && user.role === 'admin'">
              <router-link class="nav-link" to="/admin">Admin</router-link>
            </li>
            <li class="nav-item" v-if="user && user.role === 'staff'">
              <router-link class="nav-link" to="/staff">Staff</router-link>
            </li>
            <li class="nav-item" v-if="user && user.role === 'user'">
              <router-link class="nav-link" to="/user">Dashboard</router-link>
            </li>
          </ul>
          <div class="d-flex align-items-center text-light">
            <span v-if="user" class="me-3">{{ user.name }} ({{ user.role }})</span>
            <button v-if="user" class="btn btn-outline-light btn-sm" @click="logout">Logout</button>
          </div>
        </div>
      </div>
    </nav>

    <div class="container my-4">
      <router-view @auth-changed="refreshUser"></router-view>
    </div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      user: null,
    }
  },
  methods: {
    async refreshUser() {
      try {
        const response = await this.$axios.get('/api/auth/profile')
        this.user = response.data.user
        localStorage.setItem('tma_user', JSON.stringify(this.user))
      } catch (error) {
        this.user = JSON.parse(localStorage.getItem('tma_user') || 'null')
      }
    },
    logout() {
      this.$axios.post('/api/auth/logout').finally(() => {
        localStorage.removeItem('tma_user')
        this.refreshUser()
        this.$router.push('/')
      })
    },
  },
  mounted() {
    this.refreshUser()
  },
}
</script>
