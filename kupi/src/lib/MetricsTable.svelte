<script lang="ts">
import { Pagination } from '@skeletonlabs/skeleton-svelte';
import IconArrowLeft from '@lucide/svelte/icons/arrow-left';
import IconArrowRight from '@lucide/svelte/icons/arrow-right';
import IconEllipsis from '@lucide/svelte/icons/ellipsis';
import IconFirst from '@lucide/svelte/icons/chevrons-left';
import IconLast from '@lucide/svelte/icons/chevron-right';
import type { ClusterMetrics } from '../types/metrics';
import { onMount } from 'svelte';
import { getAllMetrics } from '../services/metrics';

let metrics: ClusterMetrics[] = [];
let loading = true;
let error = '';

let page = 1;
let size = 10;

onMount(async () => {
  loading = true;
  error = '';
  try {
    metrics = await getAllMetrics();
  } catch (e) {
    error = 'Error al cargar métricas';
  } finally {
    loading = false;
  }
});

function slicedMetrics() {
  return metrics.slice((page - 1) * size, page * size);
}
</script>

<section class="space-y-4">
  {#if loading}
    <div class="text-center py-8">Cargando métricas...</div>
  {:else if error}
    <div class="text-center text-red-600 py-8">{error}</div>
  {:else}
    <!-- Table -->
    <div class="table-wrap" style="max-height: 420px; overflow-y: auto;">
      <table class="table table-fixed caption-bottom">
        <thead>
          <tr>
            <th>ID</th>
            <th>Código cliente</th>
            <th>Cluster</th>
            <th>Cluster T30 Mean</th>
            <th># Cupones</th>
            <th>Días Expiración</th>
            <th>% Desc.</th>
            <th>% Incentivo</th>
          </tr>
        </thead>
        <tbody class="[&>tr]:hover:preset-tonal-primary">
          {#each slicedMetrics() as m}
            <tr>
              <td>{m.id}</td>
              <td>{m.customer_code}</td>
              <td>{m.cluster}</td>
              <td>{typeof m.cluster_t30_mean === 'number' ? m.cluster_t30_mean.toFixed(2) : m.cluster_t30_mean}</td>
              <td>{m.number_of_coupons}</td>
              <td>{typeof m.expiration_days === 'number' ? m.expiration_days.toFixed(2) : m.expiration_days}</td>
              <td>{typeof m.percentage_off === 'number' ? m.percentage_off.toFixed(2) : m.percentage_off}</td>
              <td>{typeof m.incentive_percentage === 'number' ? m.incentive_percentage.toFixed(2) : m.incentive_percentage}</td>
            </tr>
          {/each}
        </tbody>
      </table>
    </div>
    <!-- Footer -->
    <footer class="flex justify-between">
      <select name="size" id="size" class="select max-w-[150px]" value={size} on:change={(e) => (size = Number(e.currentTarget.value))}>
        {#each [5, 10, 20, 50] as v}
          <option value={v}>Items {v}</option>
        {/each}
        <option value={metrics.length}>Mostrar todos</option>
      </select>
      <Pagination
        data={metrics}
        {page}
        onPageChange={(e) => (page = e.page)}
        pageSize={size}
        onPageSizeChange={(e) => (size = e.pageSize)}
        siblingCount={4}
      >
        {#snippet labelEllipsis()}<IconEllipsis class="size-4" />{/snippet}
        {#snippet labelNext()}<IconArrowRight class="size-4" />{/snippet}
        {#snippet labelPrevious()}<IconArrowLeft class="size-4" />{/snippet}
        {#snippet labelFirst()}<IconFirst class="size-4" />{/snippet}
        {#snippet labelLast()}<IconLast class="size-4" />{/snippet}
      </Pagination>
    </footer>
  {/if}
</section>
