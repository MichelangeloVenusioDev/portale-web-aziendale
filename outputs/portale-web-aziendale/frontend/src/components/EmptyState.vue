<template>
  <section class="empty-state">
    <strong>{{ title }}</strong>
    <p>{{ message }}</p>
  </section>
</template>

<script setup>
defineProps({
  title: String,
  message: String,
});
</script>

