<template>
  <div class="dashboard">
    <h1>Gas Production Dashboard</h1>
    <ProductionChart />
  </div>
</template>

<script setup>
import ProductionChart from '../components/ProductionChart.vue'
</script>

<style scoped>
.dashboard {
  padding: 1rem;
}
</style>
