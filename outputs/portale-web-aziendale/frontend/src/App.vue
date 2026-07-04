<template>
  <div class="app-shell">
    <aside class="sidebar">
      <div class="brand">
        <span class="brand-mark">A</span>
        <div>
          <strong>Azienda Portal</strong>
          <small>Business operating system</small>
        </div>
      </div>

      <nav class="nav">
        <RouterLink to="/">Dashboard</RouterLink>
        <RouterLink to="/portal">Portale</RouterLink>
        <RouterLink to="/projects">Case Studies</RouterLink>
        <RouterLink to="/workflow">Workflow</RouterLink>
        <RouterLink to="/register">Registrazione</RouterLink>
      </nav>

      <div class="sidebar-card">
        <span class="eyebrow">Admin</span>
        <p>Il pannello Django e disponibile su <strong>/admin</strong> nel backend.</p>
      </div>
    </aside>

    <main class="main">
      <header class="topbar">
        <div>
          <span class="eyebrow">Portale Web Aziendale</span>
          <h1>{{ pageTitle }}</h1>
        </div>
        <div class="language-pill">IT / EN</div>
      </header>
      <RouterView />
    </main>
  </div>
</template>

<script setup>
import { computed } from "vue";
import { useRoute } from "vue-router";

const route = useRoute();
const titles = {
  "/": "Dashboard analytics",
  "/portal": "Contenuti, SEO e newsletter",
  "/projects": "Portfolio progetti",
  "/workflow": "Automazioni e task",
  "/register": "User registration",
};
const pageTitle = computed(() => titles[route.path] || "Azienda Portal");
</script>

