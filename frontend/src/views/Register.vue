<template>
  <div class="row justify-content-center">
    <div class="col-md-6">
      <div class="card shadow-sm">
        <div class="card-body">
          <h2 class="card-title mb-4">User Registration</h2>
          <form @submit.prevent="submitRegister">
            <div class="mb-3">
              <label class="form-label">Name</label>
              <input v-model="name" class="form-control" required />
            </div>
            <div class="mb-3">
              <label class="form-label">Email</label>
              <input v-model="email" type="email" class="form-control" required />
            </div>
            <div class="mb-3">
              <label class="form-label">Phone</label>
              <input v-model="phone" type="tel" class="form-control" />
            </div>
            <div class="mb-3">
              <label class="form-label">Password</label>
              <input v-model="password" type="password" class="form-control" required minlength="6" />
            </div>
            <button type="submit" class="btn btn-success w-100">Register</button>
            <div v-if="error" class="alert alert-danger mt-3">{{ error }}</div>
            <div v-if="success" class="alert alert-success mt-3">{{ success }}</div>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      name: '',
      email: '',
      phone: '',
      password: '',
      error: null,
      success: null,
    }
  },
  methods: {
    submitRegister() {
      this.error = null
      this.$axios
        .post('/api/auth/register', {
          name: this.name,
          email: this.email,
          phone: this.phone,
          password: this.password,
        })
        .then((response) => {
          this.success = 'Registration successful. Please login.'
          this.name = ''
          this.email = ''
          this.phone = ''
          this.password = ''
        })
        .catch((err) => {
          this.error = err.response?.data?.error || 'Registration failed.'
        })
    },
  },
}
</script>
