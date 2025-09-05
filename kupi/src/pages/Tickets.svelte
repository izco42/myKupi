<script lang="ts">
  export let message = "Página 1";
  import CouponsTable from "../lib/CouponsTable.svelte";
</script>

<div class="flex flex-col items-center justify-center h-[60vh]">
  <h1 class="text-3xl font-bold">{message}</h1>
  <p class="mt-2 text-lg text-neutral-500">Esta es la página de tickets.</p>
</div>
