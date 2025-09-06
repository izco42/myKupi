<script lang="ts">
  import MetricsTable from '../lib/MetricsTable.svelte';
  import RevenueTable from '../lib/RevenueTable.svelte';
  import NetGainBox from '../lib/NetGainBox.svelte';
  import CalendarHeatmap from '../lib/CalendarHeatmap.svelte';
</script>

<style>
.metrics-grid {
  margin-left: 250px;
  display: grid;
  grid-template-columns: 1fr 1fr;
  grid-template-rows: 260px 1fr;
  gap: 2rem;
  min-height: 100vh;
  width: calc(100vw - 250px);
  max-width: calc(100vw - 250px);
  box-sizing: border-box;
  padding: 2rem 1rem;
  overflow-x: hidden;
}
.metrics-box {
  background: var(--surface-2, #fff);
  border-radius: 1.5rem;
  box-shadow: 0 2px 8px rgba(0,0,0,0.08);
  padding: 2rem;
  display: flex;
  flex-direction: column;
  min-width: 0;
}
.metrics-title {
  font-size: 1.25rem;
  font-weight: 700;
  color: #444;
  margin-bottom: 1rem;
}
.metrics-placeholder {
  color: #bbb;
  text-align: center;
  margin: auto;
}
</style>

<div class="metrics-grid">
  <!-- Superior Izquierda: Ganancias netas -->
  <div class="metrics-box" style="grid-column: 1; grid-row: 1;">
    <div class="metrics-title">Ganancias netas</div>
    <NetGainBox />
  </div>
  <!-- Superior Derecha: Calendar Heatmap -->
  <div class="metrics-box" style="grid-column: 2; grid-row: 1;">
    <div class="metrics-title">Ganancias por ventana (Calendar Heatmap)</div>
    <CalendarHeatmap />
  </div>
  <!-- Inferior Izquierda: Tabla de métricas -->
  <div class="metrics-box" style="grid-column: 1; grid-row: 2;">
    <div class="metrics-title">Tabla de métricas</div>
    <MetricsTable />
  </div>
  <!-- Inferior Derecha: Tabla de revenue -->
  <div class="metrics-box" style="grid-column: 2; grid-row: 2;">
    <div class="metrics-title">Tabla de ganancias</div>
    <RevenueTable />
  </div>
</div>
