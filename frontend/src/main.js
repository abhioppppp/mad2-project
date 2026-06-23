import { createApp } from 'vue'
import App from './App.vue'
import router from './router/index.js'
import axios from 'axios'
import 'bootstrap/dist/js/bootstrap.bundle.min.js'

axios.defaults.withCredentials = true
axios.defaults.baseURL = 'http://localhost:5000'

const app = createApp(App)
app.config.globalProperties.$axios = axios
app.use(router)
app.mount('#app')
