<script lang="ts">
  import { scaleSequential, interpolatePlasma, extent } from 'd3';
  import Legend from './Legend.svelte';
  import { onMount } from 'svelte';
  import { getRevenueWindows } from '../services/revenue';

  const COLUMNS = 19;
  let data: { date: string, value: number }[] = [];
  let loading = true;
  let error: string | null = null;

  onMount(async () => {
    loading = true;
    error = null;
    try {
      data = await getRevenueWindows(38);
    } catch (e: any) {
      error = e?.detail || e?.message || 'Error al cargar datos';
    } finally {
      loading = false;
    }
  });

  // Escala de color según el valor
  $: ext = extent(data, d => d.value);
  $: min = ext[0] ?? 0;
  $: max = ext[1] ?? 1;
  $: color = scaleSequential(interpolatePlasma).domain([min, max]);
</script>

<!-- svelte-ignore css_unused_selector -->
<style>
.heatmap-label {
  font-size: 0.9rem;
  text-anchor: middle;
  fill: #444;
}
</style>

{#if loading}
  <div style="text-align:center; padding:2rem;">Cargando datos...</div>
{:else if error}
  <div style="color:red; text-align:center; padding:2rem;">{error}</div>
{:else}
  <Legend {color} title="Ganancia neta" tickFormat=",.0f" width={800} marginLeft={40} />
  <svg width={800} height={120} style="max-width:100%">
    {#each data as d, i}
      {@const col = i % COLUMNS}
      {@const row = Math.floor(i / COLUMNS)}
      <rect
        x={col * 40}
        y={10 + row * 50}
        width={35}
        height={35}
        rx={6}
        fill={color(d.value)}
      >
        <title>{d.date}: {d.value}</title>
      </rect>
    {/each}
  </svg>
{/if}
