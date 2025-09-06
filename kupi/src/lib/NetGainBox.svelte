<script lang="ts">
import { onMount } from 'svelte';
import { getNetGain } from '../services/revenue';

let netGain: number | null = null;
let loading = true;
let error = '';

onMount(async () => {
  loading = true;
  error = '';
  try {
    const value = await getNetGain();
    netGain = typeof value === 'number' ? value : 0;
  } catch (e) {
    error = 'Error al cargar la ganancia neta';
    netGain = null;
  } finally {
    loading = false;
  }
});
</script>

<div class="flex flex-col items-center justify-center h-full">
  {#if loading}
    <span class="text-neutral-400">Cargando...</span>
  {:else if error}
    <span class="text-red-600">{error}</span>
  {:else if netGain !== null}
    <span class="text-3xl font-bold {netGain > 0 ? 'text-green-600' : netGain < 0 ? 'text-red-600' : 'text-neutral-700'}">
      {netGain > 0 ? '+' : netGain < 0 ? '-' : ''}{Math.abs(netGain).toFixed(2)}
    </span>
    <span class="text-sm text-neutral-500 mt-2">Ganancia neta historica</span>
  {/if}
</div>
