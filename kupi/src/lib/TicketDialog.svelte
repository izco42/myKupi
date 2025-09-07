<script lang="ts">
  import { Modal } from '@skeletonlabs/skeleton-svelte';
  export let open: boolean;
  export let ticket: any = null;
  export let onCancel: () => void;
  export let onConfirm: () => void;

  import { onMount, onDestroy } from 'svelte';

  function handleCancel() {
    if (onCancel) onCancel();
  }
  function handleConfirm() {
    if (onConfirm) onConfirm();
  }

  // Shortcut: Enter para confirmar
  function handleKeydown(e: KeyboardEvent) {
    if (open && e.key === 'Enter') {
      e.preventDefault();
      handleConfirm();
    }
  }
  onMount(() => {
    window.addEventListener('keydown', handleKeydown);
  });
  onDestroy(() => {
    window.removeEventListener('keydown', handleKeydown);
  });
</script>

<Modal
  open={open}
  onOpenChange={(e) => (open = e.open)}
  contentBase="card bg-surface-100-900 p-8 space-y-4 shadow-xl max-w-screen-sm"
  backdropClasses="backdrop-blur-sm"
>
  {#snippet content()}
    <header class="flex justify-between items-center mb-8">
      <h2 class="h2 text-black-800">-- Registrar ticket --</h2>
    </header>
    <article>
      {#if ticket}
        <div class="flex flex-col gap-4">
          <div class="flex flex-col">
            <span class="text-xs text-gray-500 font-mono mb-1">Folio</span>
            <span class="bg-gray-100 text-gray-900 px-4 py-2 rounded font-mono tracking-wide text-lg shadow w-full">{ticket.folio}</span>
          </div>
          <div class="flex flex-col">
            <span class="text-xs text-gray-500 font-mono mb-1">Total</span>
            <span class="bg-gray-100 text-gray-900 px-4 py-2 rounded font-mono tracking-wide text-lg shadow w-full">{ticket.total}</span>
          </div>
          <div class="flex flex-col">
            <span class="text-xs text-gray-500 font-mono mb-1">Código cliente</span>
            <span class="bg-gray-100 text-gray-900 px-4 py-2 rounded font-mono tracking-wide text-lg shadow w-full">{ticket.customer_code}</span>
          </div>
        </div>
      {:else}
        <div class="text-neutral-500">No se encontró información del ticket.</div>
      {/if}
    </article>
    <footer class="flex justify-end gap-4 mt-6">
      <button type="button" class="btn preset-tonal" on:click={handleCancel}>Cancelar</button>
      <button type="button" class="btn preset-filled" on:click={handleConfirm}>
        Confirmar
        <span class="ml-3 px-2 py-1 rounded text-xs font-mono shadow bg-gray-200 text-gray-700 border border-gray-300">Enter</span>
      </button>
    </footer>
  {/snippet}
</Modal>
