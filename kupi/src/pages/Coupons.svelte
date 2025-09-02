<script lang="ts">
  import ZoomScan from "../assets/ZoomScan.svelte";
  import Cancel from "../assets/Cancel.svelte";
  import { redeemCoupon, undoRedeemCoupon } from "../services/coupons";
  export let message = "Panel de Cupones";
  let selectedTab = "redeem";
  export let panelScale = 1.3; //tamaño del panel

  // Variables y función para el formulario de canje
  let code = "";
  let phone = "";
  let redeemMessage = "";
  let redeemError = "";

  async function handleRedeem() {
    redeemMessage = "";
    redeemError = "";
    try {
      const result = await redeemCoupon(code, phone);
      redeemMessage = result.message || "Cupón canjeado correctamente.";
      code = "";
      phone = "";
    } catch (err) {
      if (typeof err === "object" && err !== null && "detail" in err) {
        redeemError = (err as any).detail || "Error al canjear el cupón.";
      } else {
        redeemError = "Error al canjear el cupón.";
      }
    }
  }

  // Variables y función para el formulario de cancelar canje
  let undoRedeemMessage = "";
  let undoRedeemError = "";

  async function handleUndoRedeem() {
    undoRedeemMessage = "";
    undoRedeemError = "";
    try {
      const result = await undoRedeemCoupon(code, phone);
      undoRedeemMessage = result.message || "Canje cancelado correctamente.";
      code = "";
      phone = "";
    } catch (err) {
      if (typeof err === "object" && err !== null && "detail" in err) {
        undoRedeemError = (err as any).detail || "Error al cancelar el canje.";
      } else {
        undoRedeemError = "Error al cancelar el canje.";
      }
    }
  }

</script>

<div
  class="flex flex-col items-center justify-center min-h-screen py-8 overflow-auto"
  style="transform: scale({panelScale});"
>
  <div
    class="w-full max-w-2xl mb-8 p-6 border-4 border-dotted border-neutral-500 rounded-xl bg-white flex flex-col items-center"
  >
    <h1 class="text-4xl font-bold">{message}</h1>
    <p class="mt-4 text-2xl text-neutral-700">
      Realiza canjes y cancelaciones de cupones
    </p>
  </div>

  <div class="mt-12 w-full max-w-2xl">
    <div class="flex justify-center border-b-2 mb-8 gap-8">
      <button
        class="flex items-center gap-3 px-6 py-3 text-2xl focus:outline-none transition-colors border-b-4 rounded-t"
        class:selected={selectedTab === "redeem"}
        on:click={() => (selectedTab = "redeem")}
        style="border-color: {selectedTab === 'redeem'
          ? '#2563eb'
          : 'transparent'}; color: {selectedTab === 'redeem'
          ? '#2563eb'
          : '#6b7280'}"
      >
        <ZoomScan className="w-8 h-8" />
        <span>Canjear cupón</span>
      </button>
      <button
        class="flex items-center gap-3 px-6 py-3 text-2xl focus:outline-none transition-colors border-b-4 rounded-t"
        class:selected={selectedTab === "undo"}
        on:click={() => (selectedTab = "undo")}
        style="border-color: {selectedTab === 'undo'
          ? '#dc2626'
          : 'transparent'}; color: {selectedTab === 'undo'
          ? '#dc2626'
          : '#6b7280'}"
      >
        <Cancel className="w-8 h-8" />
        <span>Cancelar canje</span>
      </button>
    </div>

    {#if selectedTab === "redeem"}
      <form
        class="p-8 border-2 rounded-xl bg-neutral-50 text-xl flex flex-col gap-6 items-center w-full"
        on:submit|preventDefault={handleRedeem}
      >
        <div class="w-full flex flex-col gap-2">
          <label for="code" class="text-lg font-semibold text-neutral-700"
            >Código de cupón</label
          >
          <input
            id="code"
            type="text"
            bind:value={code}
            required
            class="border border-neutral-400 rounded px-4 py-2 text-lg bg-white focus:outline-none focus:border-neutral-700"
          />
        </div>
        <div class="w-full flex flex-col gap-2">
          <label for="phone" class="text-lg font-semibold text-neutral-700"
            >Teléfono</label
          >
          <input
            id="phone"
            type="text"
            bind:value={phone}
            required
            class="border border-neutral-400 rounded px-4 py-2 text-lg bg-white focus:outline-none focus:border-neutral-700"
          />
        </div>
        <button
          type="submit"
          class="mt-4 px-6 py-3 bg-neutral-800 text-white rounded-lg text-xl font-bold hover:bg-neutral-900 transition"
          >Canjear</button
        >
        {#if redeemMessage}
          <div class="mt-4 text-lg text-green-600">{redeemMessage}</div>
        {/if}
        {#if redeemError}
          <div class="mt-4 text-lg text-red-600">{redeemError}</div>
        {/if}
      </form>
    {:else if selectedTab === "undo"}
      <form
        class="p-8 border-2 rounded-xl bg-neutral-50 text-xl flex flex-col gap-6 items-center w-full"
        on:submit|preventDefault={handleUndoRedeem}
      >
        <div class="w-full flex flex-col gap-2">
          <label for="code" class="text-lg font-semibold text-neutral-700"
            >Código de cupón</label
          >
          <input
            id="code"
            type="text"
            bind:value={code}
            required
            class="border border-neutral-400 rounded px-4 py-2 text-lg bg-white focus:outline-none focus:border-neutral-700"
          />
        </div>
        <div class="w-full flex flex-col gap-2">
          <label for="phone" class="text-lg font-semibold text-neutral-700"
            >Teléfono</label
          >
          <input
            id="phone"
            type="text"
            bind:value={phone}
            required
            class="border border-neutral-400 rounded px-4 py-2 text-lg bg-white focus:outline-none focus:border-neutral-700"
          />
        </div>
        <button
          type="submit"
          class="mt-4 px-6 py-3 bg-neutral-800 text-white rounded-lg text-xl font-bold hover:bg-neutral-900 transition"
          >Canjear</button
        >
        {#if undoRedeemMessage}
          <div class="mt-4 text-lg text-green-600">{undoRedeemMessage}</div>
        {/if}
        {#if redeemError}
          <div class="mt-4 text-lg text-red-600">{undoRedeemError}</div>
        {/if}
      </form>
    {/if}
  </div>
</div>
