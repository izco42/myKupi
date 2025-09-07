<script lang="ts">
import { Pagination } from '@skeletonlabs/skeleton-svelte';
import IconArrowLeft from '@lucide/svelte/icons/arrow-left';
import IconArrowRight from '@lucide/svelte/icons/arrow-right';
import IconEllipsis from '@lucide/svelte/icons/ellipsis';
import IconFirst from '@lucide/svelte/icons/chevrons-left';
import IconLast from '@lucide/svelte/icons/chevron-right';
import type { Ticket } from '../types/ticket';
import { onMount } from 'svelte';
import { getAllTickets } from '../services/tickets';

let tickets: Ticket[] = [];
let loading = true;
let error = '';

let page = 1;
let size = 10;

onMount(async () => {
  loading = true;
  error = '';
  try {
    tickets = await getAllTickets();
  } catch (e) {
    error = 'Error al cargar tickets';
  } finally {
    loading = false;
  }
});

function slicedTickets() {
  return tickets.slice((page - 1) * size, page * size);
}
</script>

<section class="space-y-4">
  {#if loading}
    <div class="text-center py-8">Cargando tickets...</div>
  {:else if error}
    <div class="text-center text-red-600 py-8">{error}</div>
  {:else}
    <!-- Table -->
    <div class="table-wrap" style="height: 640px; overflow-y: auto;">
      <table class="table table-fixed caption-bottom">
        <thead>
          <tr>
            <th>ID</th>
            <th>Folio</th>
            <th>Total</th>
            <th>Código cliente</th>
            <th>Creado en</th>
          </tr>
        </thead>
        <tbody class="[&>tr]:hover:preset-tonal-primary">
          {#each slicedTickets() as t}
            <tr>
              <td>{t.id}</td>
              <td>{t.folio}</td>
              <td>${t.total.toFixed(2)}</td>
              <td>{t.customer_code}</td>
              <td>{t.created_at ? t.created_at.slice(0,10) : '-'}</td>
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
        <option value={tickets.length}>Mostrar todos</option>
      </select>
      <Pagination
        data={tickets}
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
