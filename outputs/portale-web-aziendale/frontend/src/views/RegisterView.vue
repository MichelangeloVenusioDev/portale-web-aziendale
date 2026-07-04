<template>
  <section class="register-layout">
    <form class="panel form-panel" @submit.prevent="register">
      <h3>Crea un account</h3>
      <label>Username
        <input v-model="form.username" required />
      </label>
      <label>Email
        <input v-model="form.email" type="email" required />
      </label>
      <label>Password
        <input v-model="form.password" type="password" minlength="8" required />
      </label>
      <label>Azienda
        <input v-model="form.company" />
      </label>
      <label>Lingua preferita
        <select v-model="form.preferred_language">
          <option value="it">Italiano</option>
          <option value="en">English</option>
        </select>
      </label>
      <button>Registrati</button>
      <p v-if="message" class="success">{{ message }}</p>
    </form>

    <div class="panel accent-panel">
      <h3>Area utenti</h3>
      <p>
        La registrazione crea un utente Django e un profilo aziendale. Da qui puoi
        estendere login, ruoli e permessi granulari.
      </p>
    </div>
  </section>
</template>

<script setup>
import { ref } from "vue";
import { api } from "../api";

const message = ref("");
const form = ref({
  username: "",
  email: "",
  password: "",
  company: "",
  preferred_language: "it",
});

async function register() {
  await api.post("/register/", form.value);
  message.value = "Utente creato. Ora puoi vederlo nel pannello admin.";
  form.value = { username: "", email: "", password: "", company: "", preferred_language: "it" };
}
</script>

