
<script lang="ts">
import { Pagination } from '@skeletonlabs/skeleton-svelte';
import IconArrowLeft from '@lucide/svelte/icons/arrow-left';
import IconArrowRight from '@lucide/svelte/icons/arrow-right';
import IconEllipsis from '@lucide/svelte/icons/ellipsis';
import IconFirst from '@lucide/svelte/icons/chevrons-left';
import IconLast from '@lucide/svelte/icons/chevron-right';
import { onMount } from 'svelte';
import { getAllCoupons } from '../services/coupons';
import type { Coupon } from '../types/coupon';

let coupons: Coupon[] = [];
let loading = true;
let error = '';

let page = 1;
let size = 10;

onMount(async () => {
  loading = true;
  error = '';
  try {
    coupons = await getAllCoupons();
  } catch (e) {
    error = 'Error al cargar cupones';
  } finally {
    loading = false;
  }
});

function slicedCoupons() {
  return coupons.slice((page - 1) * size, page * size);
}
</script>


<section class="space-y-4">
  {#if loading}
    <div class="text-center py-8">Cargando cupones...</div>
  {:else if error}
    <div class="text-center text-red-600 py-8">{error}</div>
  {:else}
    <!-- Table -->
    <div class="table-wrap" style="height:640px; overflow-y: auto;">
      <table class="table table-fixed caption-bottom">
        <thead>
          <tr>
            <th>ID</th>
            <th>Código</th>
            <th>Código cliente</th>
            <th>Expira</th>
            <th>% Desc.</th>
            <th>% Incentivo</th>
            <th>Alcanzar</th>
            <th>¿Válido?</th>
            <th>Usado en</th>
          </tr>
        </thead>
        <tbody class="[&>tr]:hover:preset-tonal-primary">
          {#each slicedCoupons() as c}
            <tr>
              <td>{c.id}</td>
              <td>{c.code}</td>
              <td>{c.customer_code}</td>
              <td>{c.expiration_date ? c.expiration_date.slice(0,10) : '-'}</td>
              <td>{c.percentage_off !== undefined && c.percentage_off !== null ? c.percentage_off.toFixed(2) : '-'}</td>
              <td>{c.incentive_percentage !== undefined && c.incentive_percentage !== null ? c.incentive_percentage.toFixed(2) : '-'}</td>
              <td>{c.amount !== undefined && c.amount !== null ? c.amount.toFixed(2) : '-'}</td>
              <td>{c.is_valid ? 'Sí' : 'No'}</td>
              <td class="text-right">{c.used_at ? c.used_at.slice(0,10) : '-'}</td>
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
        <option value={coupons.length}>Mostrar todos</option>
      </select>
      <Pagination
        data={coupons}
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
