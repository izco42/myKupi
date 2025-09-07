<script lang="ts">
import { Pagination } from '@skeletonlabs/skeleton-svelte';
import IconArrowLeft from '@lucide/svelte/icons/arrow-left';
import IconArrowRight from '@lucide/svelte/icons/arrow-right';
import IconEllipsis from '@lucide/svelte/icons/ellipsis';
import IconFirst from '@lucide/svelte/icons/chevrons-left';
import IconLast from '@lucide/svelte/icons/chevron-right';
import type { User } from '../types/user';
import { onMount } from 'svelte';
import { getAllUsers } from '../services/users';

let users: User[] = [];
let loading = true;
let error = '';

let page = 1;
let size = 10;

onMount(async () => {
  loading = true;
  error = '';
  try {
    users = await getAllUsers();
  } catch (e) {
    error = 'Error al cargar usuarios';
  } finally {
    loading = false;
  }
});

function slicedUsers() {
  return users.slice((page - 1) * size, page * size);
}
</script>

<section class="space-y-4">
  {#if loading}
    <div class="text-center py-8">Cargando usuarios...</div>
  {:else if error}
    <div class="text-center text-red-600 py-8">{error}</div>
  {:else}
    <!-- Table -->
    <div class="table-wrap" style="height: 640px; overflow-y: auto;">
      <table class="table table-fixed caption-bottom">
        <thead>
          <tr>
            <th>Código cliente</th>
            <th>Nombre</th>
            <th>Activo</th>
            <th>Creado en</th>
            <th>Telegram ID</th>
          </tr>
        </thead>
        <tbody class="[&>tr]:hover:preset-tonal-primary">
          {#each slicedUsers() as u}
            <tr>
              <td>{u.customer_code}</td>
              <td>{u.full_name}</td>
              <td>{u.is_active ? 'Sí' : 'No'}</td>
              <td>{u.created_at ? u.created_at.slice(0,10) : '-'}</td>
              <td>{u.telegram_id ?? '-'}</td>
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
        <option value={users.length}>Mostrar todos</option>
      </select>
      <Pagination
        data={users}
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
