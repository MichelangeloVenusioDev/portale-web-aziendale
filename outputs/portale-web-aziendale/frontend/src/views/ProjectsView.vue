<template>
  <section class="projects-grid">
    <article v-for="project in projects" :key="project.id" class="project-card">
      <div class="project-topline">
        <span>{{ project.industry }}</span>
        <strong>{{ project.impact_score }}/100</strong>
      </div>
      <h3>{{ project.name }}</h3>
      <p>{{ project.summary }}</p>
      <dl>
        <dt>Cliente</dt><dd>{{ project.client }}</dd>
        <dt>Sfida</dt><dd>{{ project.challenge }}</dd>
        <dt>Risultato</dt><dd>{{ project.result }}</dd>
      </dl>
    </article>
  </section>
  <EmptyState v-if="!projects.length" title="Nessun case study" message="Esegui il seed demo o aggiungi progetti dall'admin." />
</template>

<script setup>
import { onMounted, ref } from "vue";
import EmptyState from "../components/EmptyState.vue";
import { list } from "../api";

const projects = ref([]);
onMounted(async () => {
  projects.value = await list("/projects/");
});
</script>

