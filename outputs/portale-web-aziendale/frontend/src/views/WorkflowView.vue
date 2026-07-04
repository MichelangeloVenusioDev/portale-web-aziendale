<template>
  <section class="workflow-board">
    <div v-for="status in statuses" :key="status.value" class="workflow-column">
      <h3>{{ status.label }}</h3>
      <article v-for="task in grouped[status.value]" :key="task.id" class="task-card">
        <strong>{{ task.title }}</strong>
        <p>{{ task.description || "Task operativo del portale." }}</p>
        <span>Owner: {{ task.owner || "Team" }}</span>
      </article>
    </div>
  </section>
</template>

<script setup>
import { computed, onMounted, ref } from "vue";
import { list } from "../api";

const tasks = ref([]);
const statuses = [
  { value: "todo", label: "Da fare" },
  { value: "in_progress", label: "In corso" },
  { value: "review", label: "Review" },
  { value: "done", label: "Fatto" },
];

const grouped = computed(() =>
  statuses.reduce((acc, status) => {
    acc[status.value] = tasks.value.filter((task) => task.status === status.value);
    return acc;
  }, {})
);

onMounted(async () => {
  tasks.value = await list("/workflows/tasks/");
});
</script>

