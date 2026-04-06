<script setup>
import { ref } from 'vue'

const location = ref('')
const bedrooms = ref('')
const bathrooms = ref('')
const area = ref('')

const results = ref({})
const loading = ref(false)

const predict = async () => {
  loading.value = true
  results.value = {}

  const res = await fetch('http://127.0.0.1:5000/predict', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      location: location.value,
      bedrooms: Number(bedrooms.value),
      bathrooms: Number(bathrooms.value),
      area: Number(area.value)
    })
  })

  const data = await res.json()
  results.value = data

  loading.value = false
}
</script>

<template>
  <div style="padding: 40px; text-align: center;">
    <h1> House Price Predictor</h1>

    <input v-model="location" placeholder="Location (Suburb)" /><br /><br />
    <input v-model="bedrooms" placeholder="Bedrooms" /><br /><br />
    <input v-model="bathrooms" placeholder="Bathrooms" /><br /><br />
    <input v-model="area" placeholder="Area" /><br /><br />

    <button @click="predict">Predict</button>

    <div v-if="loading">Loading...</div>

    <div v-if="Object.keys(results).length">
      <h2>Results:</h2>

      <div v-for="(value, key) in results" :key="key" style="margin: 10px;">
        <strong>{{ key }}</strong><br />
        Price: {{ value.price }}<br />
        Confidence: {{ value.confidence }}%<br />

        <span v-if="value.is_best" style="color: green;">
          Best Model
        </span>
      </div>
    </div>
  </div>
</template>