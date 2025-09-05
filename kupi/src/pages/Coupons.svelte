<script lang="ts">
  import ZoomScan from "../assets/ZoomScan.svelte";
  import Cancel from "../assets/Cancel.svelte";
  import { redeemCoupon, undoRedeemCoupon, getCoupon } from "../services/coupons";
  import CouponDialog from "../lib/CouponDialog.svelte";
  import Snackbar from "../lib/Snackbar.svelte";
  import CouponsTable from "../lib/CouponsTable.svelte";
  let selectedTab = "redeem";

  // Atajos de teclado para tabs (F4 y F5)
  function handleTabKeydown(e: KeyboardEvent) {
    if (e.key === "F4") {
      e.preventDefault();
      selectedTab = "redeem";
    } else if (e.key === "F5") {
      e.preventDefault();
      selectedTab = "undo";
    } else if (e.key === "F12") {
      e.preventDefault();
      if (selectedTab === "redeem") {
        handleRedeem();
      } else if (selectedTab === "undo") {
        handleUndoRedeem();
      }
    }
  }

  import { onMount, onDestroy } from "svelte";
  onMount(() => {
    window.addEventListener("keydown", handleTabKeydown);
  });
  onDestroy(() => {
    window.removeEventListener("keydown", handleTabKeydown);
  });
  export let panelScale = 2; //tamaño del panel

  // Variables y función para el formulario de canje
  let code = "";
  let phone = "";

  let redeemMessage = "";
  let redeemError = "";
  let snackbarText = "";
  let snackbarColor = "green";
  let snackbarShow = false;

  // Estado para el diálogo y cupón
  let dialogOpen = false;
  let dialogCoupon: any = null;
  let dialogAction: 'redeem' | 'undo' = 'redeem';
  let dialogLoading = false;

  async function handleRedeem() {
    redeemMessage = "";
    redeemError = "";
    snackbarShow = false;
    dialogLoading = true;
    await tick();
    try {
      const coupon = await getCoupon(code, phone);
      dialogCoupon = coupon;
      dialogAction = 'redeem';
      dialogOpen = true;
    } catch (err) {
      redeemError = "Cupón no encontrado o error al consultar.";
      snackbarText = redeemError;
      snackbarColor = "var(--color-error-600, #dc2626)";
      snackbarShow = true;
    } finally {
      dialogLoading = false;
    }
  }

  // Variables y función para el formulario de cancelar canje
  let undoRedeemMessage = "";
  let undoRedeemError = "";

  import { tick } from "svelte";

  async function handleUndoRedeem() {
    undoRedeemMessage = "";
    undoRedeemError = "";
    snackbarShow = false;
    dialogLoading = true;
    await tick();
    try {
      const coupon = await getCoupon(code, phone);
      dialogCoupon = coupon;
      dialogAction = 'undo';
      dialogOpen = true;
    } catch (err) {
      undoRedeemError = "Cupón no encontrado o error al consultar.";
      snackbarText = undoRedeemError;
      snackbarColor = "var(--color-error-600, #dc2626)";
      snackbarShow = true;
    } finally {
      dialogLoading = false;
    }
  }
  // Confirmar acción desde el diálogo
  async function handleDialogConfirm() {
    dialogOpen = false;
    snackbarShow = false;
    await tick();
    try {
      let result;
      if (dialogAction === 'redeem') {
        result = await redeemCoupon(code, phone);
        redeemMessage = result.message || "Cupón canjeado correctamente.";
        snackbarText = redeemMessage;
        snackbarColor = "var(--color-success-600, #16a34a)";
      } else {
        result = await undoRedeemCoupon(code, phone);
        undoRedeemMessage = result.message || "Canje cancelado correctamente.";
        snackbarText = undoRedeemMessage;
        snackbarColor = "var(--color-success-600, #16a34a)";
      }
      snackbarShow = true;
      code = "";
      phone = "";
    } catch (err) {
      const errorMsg = (typeof err === "object" && err !== null && "detail" in err)
        ? (err as any).detail
        : "Error al procesar la acción.";
      snackbarText = errorMsg;
      snackbarColor = "var(--color-error-600, #dc2626)";
      snackbarShow = true;
    }
  }

  function handleDialogCancel() {
    dialogOpen = false;
    dialogCoupon = null;
    dialogAction = 'redeem';
  }

  let codeInputRef: HTMLInputElement | null = null;
  $: if (selectedTab && codeInputRef) {
    codeInputRef.focus();
  }
</script>

<Snackbar
  text={snackbarText}
  color={snackbarColor}
  show={snackbarShow}
  duration={3000}
/>

<style>
.coupons-grid {
  margin-left: 250px;
  display: grid;
  grid-template-columns: 1fr 4fr;
  grid-template-rows: 100vh;
  min-height: 100vh;
  width: 100vw;
  gap: 0;
}
.left-col {
  display: flex;
  flex-direction: column;
  height: 100vh;
  padding: 2rem 1rem;
  gap: 2rem;
  min-width: 650px;
}
.cheatsheet-box {
  flex: 0 0 auto;
}
.form-box {
  flex: 1 1 0;
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
}
.right-col {
  max-width: 80%;
  height: 100vh;
  padding: 2rem 1rem;
  display: flex;
  flex-direction: column;
}
.table-box {
  flex: 1 1 0;
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
  min-height: 0;
}
</style>

<div class="coupons-grid">
  <!-- Columna izquierda: cheatsheet y forms -->
  <div class="left-col">
    <!-- Cheatsheet -->
    <div class="cheatsheet-box mb-2 p-6 border-0 rounded-2xl bg-white shadow-xl flex flex-col items-start" style="border: 1px solid #e5e7eb;">
      <h1 class="text-2xl font-semibold text-neutral-800 mb-2 tracking-tight">Panel de Cupones</h1>
      <div class="w-full flex flex-col items-start gap-2 mt-2">
        <div class="text-sm text-neutral-600 mb-2">Acciones rápidas y atajos disponibles:</div>
        <div class="grid grid-cols-3 gap-6 w-full">
          <div class="flex flex-col items-center p-3 rounded-xl bg-neutral-50 border border-neutral-200 shadow-sm">
            <span class="px-2 py-1 rounded text-xs font-mono bg-neutral-200 text-neutral-700 border border-neutral-300 mb-1">F4</span>
            <span class="font-semibold text-sm text-neutral-800 mb-1">Canjear</span>
            <span class="text-xs text-neutral-600 text-center">Usa el cupón y este perderá su validez. Verifica que se cumplen las condiciones antes de aplicarlo.</span>
          </div>
          <div class="flex flex-col items-center p-3 rounded-xl bg-neutral-50 border border-neutral-200 shadow-sm">
            <span class="px-2 py-1 rounded text-xs font-mono bg-neutral-200 text-neutral-700 border border-neutral-300 mb-1">F5</span>
            <span class="font-semibold text-sm text-neutral-800 mb-1">Cancelar</span>
            <span class="text-xs text-neutral-600 text-center">Devuelve la validez inmediatamente a un cupón dentro del periodo de vigencia. Úselo si canjeó por error.</span>
          </div>
          <div class="flex flex-col items-center p-3 rounded-xl bg-neutral-50 border border-neutral-200 shadow-sm">
            <span class="px-2 py-1 rounded text-xs font-mono bg-neutral-200 text-neutral-700 border border-neutral-300 mb-1">F12</span>
            <span class="font-semibold text-sm text-neutral-800 mb-1">Enviar</span>
            <span class="text-xs text-neutral-600 text-center">Envía el formulario actual. Aplica la acción seleccionada de forma inmediata.</span>
          </div>
        </div>
      </div>
    </div>
    <!-- Forms -->
    <div class="form-box w-full">
      <div class="flex justify-center border-b-2 mb-8 gap-8">
        <button
          class={`flex items-center gap-3 px-6 py-3 text-2xl rounded-t focus:outline-none transition-colors border-b-4 font-semibold shadow-sm ${selectedTab === "redeem" ? "bg-purple-700 text-white border-purple-700" : "bg-transparent text-neutral-500 border-transparent"}`}
          on:click={() => (selectedTab = "redeem")}
        >
          <ZoomScan className="w-8 h-8" />
          <span>Canjear cupón</span>
          <span
            class={`ml-3 px-2 py-1 rounded text-xs font-mono shadow ${selectedTab === "redeem" ? "bg-purple-900 text-white" : "bg-gray-200 text-gray-700"}`}
            >F4</span
          >
        </button>
        <button
          class={`flex items-center gap-3 px-6 py-3 text-2xl rounded-t focus:outline-none transition-colors border-b-4 font-semibold shadow-sm ${selectedTab === "undo" ? "bg-yellow-400 text-white border-yellow-500" : "bg-transparent text-neutral-500 border-transparent"}`}
          on:click={() => (selectedTab = "undo")}
        >
          <Cancel className="w-8 h-8" />
          <span>Cancelar canje</span>
          <span
            class={`ml-3 px-2 py-1 rounded text-xs font-mono shadow ${selectedTab === "undo" ? "bg-yellow-600 text-white" : "bg-gray-200 text-gray-700"}`}
            >F5</span
          >
        </button>
      </div>

      {#if selectedTab === "redeem"}
        <form
          class="p-8 border border-neutral-300 rounded-2xl bg-white/80 backdrop-blur text-xl flex flex-col gap-6 items-center w-full shadow-md"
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
              bind:this={codeInputRef}
              autofocus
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
            class="mt-4 px-6 py-3 bg-purple-700 text-white rounded-xl text-xl font-bold shadow hover:bg-purple-800 transition-colors duration-200 focus:outline-none focus:ring-2 focus:ring-purple-400 flex items-center gap-2"
          >
            Canjear
            <span
              class="ml-3 px-2 py-1 rounded text-xs font-mono shadow bg-purple-900 text-white"
              >F12</span
            >
          </button>
        </form>
      {:else if selectedTab === "undo"}
        <form
          class="p-8 border border-neutral-300 rounded-2xl bg-white/80 backdrop-blur text-xl flex flex-col gap-6 items-center w-full shadow-md"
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
              bind:this={codeInputRef}
              autofocus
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
            class="mt-4 px-6 py-3 bg-yellow-500 text-white rounded-xl text-xl font-bold shadow hover:bg-yellow-600 transition-colors duration-200 focus:outline-none focus:ring-2 focus:ring-purple-400 flex items-center gap-2"
          >
            Confirmar
            <span
              class="ml-3 px-2 py-1 rounded text-xs font-mono shadow bg-yellow-600 text-white"
              >F12</span
            >
          </button>
        </form>
      {/if}
      <!-- Diálogo de confirmación de cupón, disponible para ambos flujos -->
      <CouponDialog
        open={dialogOpen}
        coupon={dialogCoupon}
        onCancel={handleDialogCancel}
        onConfirm={handleDialogConfirm}
      />
    </div>
  </div>
  <!-- Columna derecha: tabla de cupones -->
  <div class="right-col">
    <div class="table-box w-full h-full p-8 border border-neutral-300 rounded-2xl bg-white/80 backdrop-blur shadow-md flex flex-col items-center justify-center" style="min-height: 400px;">
      <h2 class="text-xl font-bold text-neutral-700 mb-4">Cupones</h2>
  <CouponsTable />
    </div>
  </div>
</div>
