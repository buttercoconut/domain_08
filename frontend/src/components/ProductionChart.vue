<template>
  <div class="chart-container">
    <LineChart :chart-data="chartData" :options="chartOptions" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Line } from 'vue-chartjs'
import { Chart, registerables } from 'chart.js'
import axios from 'axios'

Chart.register(...registerables)

const LineChart = Line

const chartData = ref({
  labels: [],
  datasets: [],
})
const chartOptions = ref({
  responsive: true,
  maintainAspectRatio: false,
})

const fetchProductionData = async () => {
  try {
    const res = await axios.get('/api/production')
    const data = res.data
    // Assume data is array of { timestamp, volume }
    const labels = data.map(d => new Date(d.timestamp).toLocaleTimeString())
    const volumes = data.map(d => d.volume)
    chartData.value = {
      labels,
      datasets: [
        {
          label: 'Volume (m³/h)',
          data: volumes,
          borderColor: 'rgba(54, 162, 235, 1)',
          backgroundColor: 'rgba(54, 162, 235, 0.2)',
          tension: 0.4,
        },
      ],
    }
  } catch (e) {
    console.error('Failed to fetch production data', e)
  }
}

onMounted(() => {
  fetchProductionData()
})
</script>

<style scoped>
.chart-container {
  width: 100%;
  height: 400px;
}
</style>
