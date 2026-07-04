<template>
  <section class="two-column">
    <form class="panel form-panel" @submit.prevent="subscribe">
      <h3>Newsletter</h3>
      <label>Nome
        <input v-model="newsletter.name" placeholder="Mario Rossi" />
      </label>
      <label>Email
        <input v-model="newsletter.email" type="email" placeholder="mario@azienda.it" required />
      </label>
      <button>Iscriviti</button>
      <p v-if="message" class="success">{{ message }}</p>
    </form>

    <div class="panel">
      <h3>SEO e contenuti</h3>
      <article v-for="page in pages" :key="page.id" class="content-item">
        <span class="status">{{ page.status }}</span>
        <h4>{{ page.title_it }}</h4>
        <p>{{ page.seo_description || page.body_it }}</p>
      </article>
      <EmptyState v-if="!pages.length" title="Contenuti vuoti" message="Aggiungi pagine dal backend admin." />
    </div>
  </section>

  <section class="panel">
    <h3>Q&A</h3>
    <div class="faq-grid">
      <details v-for="faq in faqs" :key="faq.id">
        <summary>{{ faq.question }}</summary>
        <p>{{ faq.answer }}</p>
      </details>
    </div>
  </section>
</template>

<script setup>
import { onMounted, ref } from "vue";
import EmptyState from "../components/EmptyState.vue";
import { create, list } from "../api";

const pages = ref([]);
const faqs = ref([]);
const message = ref("");
const newsletter = ref({ name: "", email: "", source: "vue_frontend", consent: true });

async function subscribe() {
  await create("/newsletter/", newsletter.value);
  message.value = "Iscrizione salvata correttamente.";
  newsletter.value = { name: "", email: "", source: "vue_frontend", consent: true };
}

onMounted(async () => {
  pages.value = await list("/pages/");
  faqs.value = await list("/faqs/");
});
</script>

