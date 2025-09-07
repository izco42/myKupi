<script lang="ts">
  import { createTicket, deleteTicket, getTicket } from "../services/tickets";
  import TicketDialog from "../lib/TicketDialog.svelte";
  import TicketCancelDialog from "../lib/TicketCancelDialog.svelte";
  import CashRegister from "../assets/CashRegister.svelte";
  import Cancel from "../assets/Cancel.svelte";
  import TicketsTable from "../lib/TicketsTable.svelte";
  import Snackbar from "../lib/Snackbar.svelte";
  let selectedTab = "register";

  // Atajos de teclado para tabs (F6 y F7)
  function handleTabKeydown(e: KeyboardEvent) {
    if (e.key === "F6") {
      e.preventDefault();
      selectedTab = "register";
    } else if (e.key === "F7") {
      e.preventDefault();
      selectedTab = "cancel";
    } else if (e.key === "F12") {
      e.preventDefault();
      if (selectedTab === "register") {
        handleRegister();
      } else if (selectedTab === "cancel") {
        handleCancel();
      }
    }
  }

  import { onMount, onDestroy, tick } from "svelte";
  onMount(() => {
    window.addEventListener("keydown", handleTabKeydown);
  });
  onDestroy(() => {
    window.removeEventListener("keydown", handleTabKeydown);
  });
  export let panelScale = 2;

  // Variables y función para el formulario de registro
  let folio = "";
  let total: number | "" = "";
  let customer_code = "";

  let registerMessage = "";
  let registerError = "";
  let snackbarText = "";
  let snackbarColor = "green";
  let snackbarShow = false;

  // Estado para el diálogo y ticket
  let dialogOpen = false;
  let dialogTicket: any = null;
  let dialogAction: 'register' | 'cancel' = 'register';
  let dialogLoading = false;

  async function handleRegister() {
    registerMessage = "";
    registerError = "";
    snackbarShow = false;
    dialogLoading = true;
    await tick();
    try {
      // Mostramos diálogo de confirmación con los datos ingresados
  dialogTicket = { folio, total, customer_code };
      dialogAction = 'register';
      dialogOpen = true;
    } catch (err) {
      registerError = "Error al preparar el registro.";
      snackbarText = registerError;
      snackbarColor = "var(--color-error-600, #dc2626)";
      snackbarShow = true;
    } finally {
      dialogLoading = false;
    }
  }

  // Variables y función para el formulario de cancelar ticket
  let cancelMessage = "";
  let cancelError = "";

  async function handleCancel() {
    cancelMessage = "";
    cancelError = "";
    snackbarShow = false;
    dialogLoading = true;
    await tick();
    try {
      // Consultamos el ticket antes de mostrar el diálogo
  const ticket = await getTicket(customer_code, folio);
  dialogTicket = ticket;
      dialogAction = 'cancel';
      dialogOpen = true;
    } catch (err) {
      cancelError = "Ticket no encontrado o error al consultar.";
      snackbarText = cancelError;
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
      if (dialogAction === 'register') {
  result = await createTicket(folio, Number(total), customer_code);
        registerMessage = result.message || "Ticket registrado correctamente.";
        snackbarText = registerMessage;
        snackbarColor = "var(--color-success-600, #16a34a)";
      } else {
  result = await deleteTicket(customer_code, folio);
        cancelMessage = result.message || "Ticket cancelado correctamente.";
        snackbarText = cancelMessage;
        snackbarColor = "var(--color-success-600, #16a34a)";
      }
      snackbarShow = true;
      folio = "";
      total = "";
  customer_code = "";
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
    dialogTicket = null;
    dialogAction = 'register';
  }

  let folioInputRef: HTMLInputElement | null = null;
  $: if (selectedTab && folioInputRef) {
    folioInputRef.focus();
  }
</script>

<Snackbar
  text={snackbarText}
  color={snackbarColor}
  show={snackbarShow}
  duration={3000}
/>

<style>
.tickets-grid {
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

<div class="tickets-grid">
  <!-- Columna izquierda: cheatsheet y forms -->
  <div class="left-col">
    <!-- Cheatsheet -->
    <div class="cheatsheet-box mb-2 p-6 border-0 rounded-2xl bg-white shadow-xl flex flex-col items-start" style="border: 1px solid #e5e7eb;">
      <h1 class="text-2xl font-semibold text-neutral-800 mb-2 tracking-tight">Panel de Tickets</h1>
      <div class="w-full flex flex-col items-start gap-2 mt-2">
        <div class="text-sm text-neutral-600 mb-2">Acciones rápidas y atajos disponibles:</div>
        <div class="grid grid-cols-3 gap-6 w-full">
          <div class="flex flex-col items-center p-3 rounded-xl bg-neutral-50 border border-neutral-200 shadow-sm">
            <span class="px-2 py-1 rounded text-xs font-mono bg-neutral-200 text-neutral-700 border border-neutral-300 mb-1">F6</span>
            <span class="font-semibold text-sm text-neutral-800 mb-1">Registrar</span>
            <span class="text-xs text-neutral-600 text-center">Crea un ticket manualmente con los datos ingresados.</span>
          </div>
          <div class="flex flex-col items-center p-3 rounded-xl bg-neutral-50 border border-neutral-200 shadow-sm">
            <span class="px-2 py-1 rounded text-xs font-mono bg-neutral-200 text-neutral-700 border border-neutral-300 mb-1">F7</span>
            <span class="font-semibold text-sm text-neutral-800 mb-1">Cancelar</span>
            <span class="text-xs text-neutral-600 text-center">Elimina un ticket existente por folio y teléfono. Úselo si se registró por error.</span>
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
          class={`flex items-center gap-3 px-6 py-3 text-2xl rounded-t focus:outline-none transition-colors border-b-4 font-semibold shadow-sm ${selectedTab === "register" ? "bg-purple-700 text-white border-purple-700" : "bg-transparent text-neutral-500 border-transparent"}`}
          on:click={() => (selectedTab = "register")}
        >
          <CashRegister className="w-8 h-8" />
          <span>Registrar ticket</span>
          <span
            class={`ml-3 px-2 py-1 rounded text-xs font-mono shadow ${selectedTab === "register" ? "bg-purple-900 text-white" : "bg-gray-200 text-gray-700"}`}
            >F6</span
          >
        </button>
        <button
          class={`flex items-center gap-3 px-6 py-3 text-2xl rounded-t focus:outline-none transition-colors border-b-4 font-semibold shadow-sm ${selectedTab === "cancel" ? "bg-yellow-400 text-white border-yellow-500" : "bg-transparent text-neutral-500 border-transparent"}`}
          on:click={() => (selectedTab = "cancel")}
        >
          <Cancel className="w-8 h-8" />
          <span>Cancelar ticket</span>
          <span
            class={`ml-3 px-2 py-1 rounded text-xs font-mono shadow ${selectedTab === "cancel" ? "bg-yellow-600 text-white" : "bg-gray-200 text-gray-700"}`}
            >F7</span
          >
        </button>
      </div>

      {#if selectedTab === "register"}
        <form
          class="p-8 border border-neutral-300 rounded-2xl bg-white/80 backdrop-blur text-xl flex flex-col gap-6 items-center w-full shadow-md"
          on:submit|preventDefault={handleRegister}
        >
          <div class="w-full flex flex-col gap-2">
            <label for="folio" class="text-lg font-semibold text-neutral-700"
              >Folio</label
            >
            <input
              id="folio"
              type="text"
              bind:value={folio}
              required
              class="border border-neutral-400 rounded px-4 py-2 text-lg bg-white focus:outline-none focus:border-neutral-700"
              bind:this={folioInputRef}
              autofocus
            />
          </div>
          <div class="w-full flex flex-col gap-2">
            <label for="total" class="text-lg font-semibold text-neutral-700"
              >Total</label
            >
            <input
              id="total"
              type="number"
              min="0"
              step="0.01"
              bind:value={total}
              required
              class="border border-neutral-400 rounded px-4 py-2 text-lg bg-white focus:outline-none focus:border-neutral-700"
            />
          </div>
          <div class="w-full flex flex-col gap-2">
            <label for="customer_code" class="text-lg font-semibold text-neutral-700"
              >Código de cliente</label
            >
            <input
              id="customer_code"
              type="text"
              bind:value={customer_code}
              required
              class="border border-neutral-400 rounded px-4 py-2 text-lg bg-white focus:outline-none focus:border-neutral-700"
            />
          </div>
          <button
            type="submit"
            class="mt-4 px-6 py-3 bg-purple-700 text-white rounded-xl text-xl font-bold shadow hover:bg-purple-800 transition-colors duration-200 focus:outline-none focus:ring-2 focus:ring-purple-400 flex items-center gap-2"
          >
            Registrar
            <span
              class="ml-3 px-2 py-1 rounded text-xs font-mono shadow bg-purple-900 text-white"
              >F12</span
            >
          </button>
        </form>
      {:else if selectedTab === "cancel"}
        <form
          class="p-8 border border-neutral-300 rounded-2xl bg-white/80 backdrop-blur text-xl flex flex-col gap-6 items-center w-full shadow-md"
          on:submit|preventDefault={handleCancel}
        >
          <div class="w-full flex flex-col gap-2">
            <label for="folio" class="text-lg font-semibold text-neutral-700"
              >Folio</label
            >
            <input
              id="folio"
              type="text"
              bind:value={folio}
              required
              class="border border-neutral-400 rounded px-4 py-2 text-lg bg-white focus:outline-none focus:border-neutral-700"
              bind:this={folioInputRef}
              autofocus
            />
          </div>
          <div class="w-full flex flex-col gap-2">
            <label for="customer_code" class="text-lg font-semibold text-neutral-700"
              >Código de cliente</label
            >
            <input
              id="customer_code"
              type="text"
              bind:value={customer_code}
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
      <!-- Diálogo de confirmación de ticket para registrar o cancelar -->
      {#if dialogAction === 'register'}
        <TicketDialog
          open={dialogOpen}
          ticket={dialogTicket}
          onCancel={handleDialogCancel}
          onConfirm={handleDialogConfirm}
        />
      {:else if dialogAction === 'cancel'}
        <TicketCancelDialog
          open={dialogOpen}
          ticket={dialogTicket}
          onCancel={handleDialogCancel}
          onConfirm={handleDialogConfirm}
        />
      {/if}
    </div>
  </div>
  <!-- Columna derecha: tabla de tickets -->
  <div class="right-col">
    <div class="table-box w-full h-full p-8 border border-neutral-300 rounded-2xl bg-white/80 backdrop-blur shadow-md flex flex-col items-center justify-center" style="min-height: 400px;">
      <h2 class="text-xl font-bold text-neutral-700 mb-4">Tickets</h2>
  <TicketsTable />
    </div>
  </div>
</div>
