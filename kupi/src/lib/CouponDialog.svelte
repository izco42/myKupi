<script lang="ts">
  import { Modal } from '@skeletonlabs/skeleton-svelte';
  export let open: boolean;
  export let coupon: any = null;
  export let onCancel: () => void;
  export let onConfirm: () => void;

  import { onMount, onDestroy } from 'svelte';
  function handleCancel() {
    onCancel && onCancel();
  }
  function handleConfirm() {
    onConfirm && onConfirm();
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
      <h2 class="h2 text-black-800">-- Cupón encontrado --</h2>
    </header>
    <article>
      {#if coupon}
        <div class="flex flex-col gap-4">
          <div class="flex flex-col">
            <span class="text-xs text-gray-500 font-mono mb-1">Código</span>
            <span class="bg-gray-100 text-gray-900 px-4 py-2 rounded font-mono tracking-wide text-lg shadow w-full">{coupon.code}</span>
          </div>
          <div class="flex flex-col">
            <span class="text-xs text-gray-500 font-mono mb-1">Código de cliente</span>
            <span class="bg-gray-100 text-gray-900 px-4 py-2 rounded font-mono tracking-wide text-lg shadow w-full">{coupon.customer_code}</span>
          </div>
          <div class="flex flex-col">
            <span class="text-xs text-gray-500 font-mono mb-1">Expira</span>
            <span class="bg-gray-100 text-gray-900 px-4 py-2 rounded font-mono tracking-wide text-lg shadow w-full">
              {coupon.expiration_date ? new Date(coupon.expiration_date).toLocaleDateString('es-MX', { year: 'numeric', month: 'long', day: 'numeric' }) : 'Sin fecha'}
            </span>
          </div>
          <div class="flex flex-col">
            <span class="text-xs text-gray-500 font-mono mb-1">Descuento</span>
            <span class="bg-gray-100 text-gray-900 px-4 py-2 rounded font-mono tracking-wide text-lg shadow w-full">
              {coupon.percentage_off ? `${(coupon.percentage_off * 100).toFixed(0)}%` : '0%'}
            </span>
          </div>
          <div class="flex flex-col">
            <span class="text-xs text-gray-500 font-mono mb-1">Monto que se debe alcanzar</span>
            <span class="bg-gray-100 text-gray-900 px-4 py-2 rounded font-mono tracking-wide text-lg shadow w-full">
              {coupon.amount !== undefined && coupon.amount !== null ? `$${coupon.amount.toFixed(2)}` : 'N/A'}
            </span>
          </div>
        </div>
      {:else}
        <div class="text-neutral-500">No se encontró información del cupón.</div>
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
