<template>
  <div class="row justify-content-center">
    <div class="col-md-5">
      <div class="card shadow-sm">
        <div class="card-body">
          <h2 class="card-title mb-4">Login</h2>
          <form @submit.prevent="submitLogin">
            <div class="mb-3">
              <label class="form-label">Email</label>
              <input v-model="email" type="email" class="form-control" required />
            </div>
            <div class="mb-3">
              <label class="form-label">Password</label>
              <input v-model="password" type="password" class="form-control" required />
            </div>
            <button type="submit" class="btn btn-primary w-100">Login</button>
            <div v-if="error" class="alert alert-danger mt-3">{{ error }}</div>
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
      email: '',
      password: '',
      error: null,
    }
  },
  methods: {
    submitLogin() {
      this.error = null
      this.$axios
        .post('/api/auth/login', {
          email: this.email,
          password: this.password,
        })
        .then((response) => {
          localStorage.setItem('tma_user', JSON.stringify(response.data.user))
          this.$emit('auth-changed')
          const role = response.data.user.role
          if (role === 'admin') this.$router.push('/admin')
          else if (role === 'staff') this.$router.push('/staff')
          else this.$router.push('/user')
        })
        .catch((err) => {
          this.error = err.response?.data?.error || 'Login failed.'
        })
    },
  },
}
</script>
