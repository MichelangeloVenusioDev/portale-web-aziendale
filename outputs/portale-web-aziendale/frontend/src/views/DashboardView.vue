<template>
  <section class="hero-panel">
    <div>
      <span class="eyebrow">Live snapshot</span>
      <h2>Un portale per contenuti, crescita e controllo operativo.</h2>
      <p>
        Dashboard direzionale, gestione utenti, newsletter, Q&A, SEO, portfolio
        progetti e automazioni editoriali in un unico ambiente.
      </p>
    </div>
    <button @click="trackLead">Registra interesse</button>
  </section>

  <section class="metrics-grid">
    <MetricCard label="Eventi tracciati" :value="summary.events || 0" hint="Analytics backend" />
    <MetricCard label="Lead value" :value="leadValue" hint="Valore pipeline stimato" />
    <MetricCard label="Lingue" :value="summary.by_language?.length || 0" hint="Supporto multilingua" />
    <MetricCard label="Moduli" value="8" hint="Admin, SEO, Q&A, workflow..." />
  </section>

  <section class="two-column">
    <div class="panel">
      <h3>Performance per evento</h3>
      <div v-for="item in summary.totals" :key="item.event_type" class="bar-row">
        <span>{{ item.event_type }}</span>
        <div class="bar"><i :style="{ width: `${Math.min(item.count * 18, 100)}%` }"></i></div>
        <strong>{{ item.count }}</strong>
      </div>
      <EmptyState
        v-if="!summary.totals?.length"
        title="Nessun dato ancora"
        message="Avvia il seed demo o crea eventi dal frontend."
      />
    </div>

    <div class="panel accent-panel">
      <h3>Roadmap intelligente</h3>
      <ul class="check-list">
        <li>SEO fields gia presenti nel modello contenuti</li>
        <li>Admin Django pronto per editor e stakeholder</li>
        <li>Workflow task per coordinare marketing e produzione</li>
        <li>API REST preparate per crescita futura</li>
      </ul>
    </div>
  </section>
</template>

<script setup>
import { computed, onMounted, ref } from "vue";
import EmptyState from "../components/EmptyState.vue";
import MetricCard from "../components/MetricCard.vue";
import { api } from "../api";

const summary = ref({});
const leadValue = computed(() => {
  const lead = summary.value.totals?.find((item) => item.event_type === "lead");
  return lead?.value ? `€${Number(lead.value).toLocaleString("it-IT")}` : "€0";
});

async function loadSummary() {
  const { data } = await api.get("/metrics/summary/");
  summary.value = data;
}

async function trackLead() {
  await api.post("/analytics/events/", {
    event_type: "lead",
    page: "dashboard",
    language: "it",
    value: 1200,
    metadata: { source: "dashboard_cta" },
  });
  await loadSummary();
}

onMounted(loadSummary);
</script>

