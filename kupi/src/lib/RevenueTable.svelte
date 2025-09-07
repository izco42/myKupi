<script lang="ts">
  import { Pagination } from "@skeletonlabs/skeleton-svelte";
  import IconArrowLeft from "@lucide/svelte/icons/arrow-left";
  import IconArrowRight from "@lucide/svelte/icons/arrow-right";
  import IconEllipsis from "@lucide/svelte/icons/ellipsis";
  import IconFirst from "@lucide/svelte/icons/chevrons-left";
  import IconLast from "@lucide/svelte/icons/chevron-right";
  import type { RevenueMetric } from "../types/revenue";
  import { onMount } from "svelte";
  import { getAllRevenue } from "../services/revenue";

  let revenue: RevenueMetric[] = [];
  let loading = true;
  let error = "";

  let page = 1;
  let size = 10;

  onMount(async () => {
    loading = true;
    error = "";
    try {
      const data = await getAllRevenue();
      revenue = Array.isArray(data) ? data : [];
      console.log(revenue);
    } catch (e) {
      error = "Error al cargar revenue";
      revenue = [];
    } finally {
      loading = false;
    }
  });

  function slicedRevenue() {
    return revenue.slice((page - 1) * size, page * size);
  }
</script>

<section class="space-y-4">
  {#if loading}
    <div class="text-center py-8">Cargando revenue...</div>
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
            <th>Ticket Base Promedio</th>
            <th>Gasto Real</th>
            <th>Diferencia</th>
            <th>fN</th>
            <th>Periodo Inicio</th>
            <th>Periodo Fin</th>
          </tr>
        </thead>
        <tbody class="[&>tr]:hover:preset-tonal-primary">
          {#each slicedRevenue() as r}
            <tr>
              <td>{r.id}</td>
              <td>{r.customer_code}</td>
              <td>{r.cluster}</td>
              <td
                >{typeof r.ticket_base_promedio === "number"
                  ? r.ticket_base_promedio.toFixed(2)
                  : r.ticket_base_promedio}</td
              >
              <td
                >{typeof r.gasto_real === "number"
                  ? r.gasto_real.toFixed(2)
                  : r.gasto_real}</td
              >
              <td
                class={typeof r.diferencia === "number"
                  ? r.diferencia > 0
                    ? "text-green-600 font-bold"
                    : r.diferencia < 0
                      ? "text-red-600 font-bold"
                      : ""
                  : ""}
              >
                {typeof r.diferencia === "number"
                  ? r.diferencia > 0
                    ? `+${r.diferencia.toFixed(2)}`
                    : r.diferencia < 0
                      ? `-${Math.abs(r.diferencia).toFixed(2)}`
                      : r.diferencia.toFixed(2)
                  : r.diferencia}
              </td>
              <td>{r.fN}</td>
              <td>{r.periodo_inicio ? r.periodo_inicio.slice(0, 10) : "-"}</td>
              <td>{r.periodo_fin ? r.periodo_fin.slice(0, 10) : "-"}</td>
            </tr>
          {/each}
        </tbody>
      </table>
    </div>
    <!-- Footer -->
    <footer class="flex justify-between">
      <select
        name="size"
        id="size"
        class="select max-w-[150px]"
        value={size}
        on:change={(e) => (size = Number(e.currentTarget.value))}
      >
        {#each [5, 10, 20, 50] as v}
          <option value={v}>Items {v}</option>
        {/each}
        <option value={revenue.length}>Mostrar todos</option>
      </select>
      <Pagination
        data={revenue}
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
