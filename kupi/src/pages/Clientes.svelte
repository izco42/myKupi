<script lang="ts">
  import { getUserByCustomerCode, activateUser, deactivateUser } from "../services/users";
  import UserDialog from "../lib/UserDialog.svelte";
  import UsersTable from "../lib/UsersTable.svelte";
  import Snackbar from "../lib/Snackbar.svelte";
  import UserUp from "../assets/UserUp.svelte";
  import UserDown from "../assets/UserDown.svelte";
  let selectedTab = "activate";

  // Atajos de teclado para tabs (F8 y F9)
  function handleTabKeydown(e: KeyboardEvent) {
    if (e.key === "F8") {
      e.preventDefault();
      selectedTab = "activate";
    } else if (e.key === "F9") {
      e.preventDefault();
      selectedTab = "deactivate";
    } else if (e.key === "F12") {
      e.preventDefault();
      if (selectedTab === "activate") {
        handleActivate();
      } else if (selectedTab === "deactivate") {
        handleDeactivate();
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

  // Formulario
  let customer_code = "";
  let snackbarText = "";
  let snackbarColor = "green";
  let snackbarShow = false;
  let dialogOpen = false;
  let dialogUser: any = null;
  let dialogAction: 'activate' | 'deactivate' = 'activate';
  let dialogLoading = false;


  async function handleActivate() {
    snackbarShow = false;
    dialogLoading = true;
    await tick();
    try {
  dialogUser = await getUserByCustomerCode(customer_code);
      dialogAction = 'activate';
      dialogOpen = true;
    } catch (err) {
      snackbarText = "Usuario no encontrado o error al consultar.";
      snackbarColor = "var(--color-error-600, #dc2626)";
      snackbarShow = true;
    } finally {
      dialogLoading = false;
    }
  }

  async function handleDeactivate() {
    snackbarShow = false;
    dialogLoading = true;
    await tick();
    try {
      dialogUser = await getUserByCustomerCode(customer_code);
      dialogAction = 'deactivate';
      dialogOpen = true;
    } catch (err) {
      snackbarText = "Usuario no encontrado o error al consultar.";
      snackbarColor = "var(--color-error-600, #dc2626)";
      snackbarShow = true;
    } finally {
      dialogLoading = false;
    }
  }

  async function handleDialogConfirm() {
    dialogOpen = false;
    snackbarShow = false;
    await tick();
    try {
      let result;
      if (dialogAction === 'activate') {
  result = await activateUser(customer_code);
        snackbarText = result.message || "Usuario activado correctamente.";
        snackbarColor = "var(--color-success-600, #16a34a)";
      } else {
  result = await deactivateUser(customer_code);
        snackbarText = result.message || "Usuario desactivado correctamente.";
        snackbarColor = "var(--color-success-600, #16a34a)";
      }
      snackbarShow = true;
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
    dialogUser = null;
    dialogAction = 'activate';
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
.clients-grid {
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

<div class="clients-grid">
  <!-- Columna izquierda: cheatsheet y forms -->
  <div class="left-col">
    <!-- Cheatsheet -->
    <div class="cheatsheet-box mb-2 p-6 border-0 rounded-2xl bg-white shadow-xl flex flex-col items-start" style="border: 1px solid #e5e7eb;">
      <h1 class="text-2xl font-semibold text-neutral-800 mb-2 tracking-tight">Panel de Clientes</h1>
      <div class="w-full flex flex-col items-start gap-2 mt-2">
        <div class="text-sm text-neutral-600 mb-2">Acciones rápidas y atajos disponibles:</div>
        <div class="grid grid-cols-3 gap-6 w-full">
          <div class="flex flex-col items-center p-3 rounded-xl bg-neutral-50 border border-neutral-200 shadow-sm">
            <span class="px-2 py-1 rounded text-xs font-mono bg-neutral-200 text-neutral-700 border border-neutral-300 mb-1">F8</span>
            <span class="font-semibold text-sm text-neutral-800 mb-1">Activar</span>
            <span class="text-xs text-neutral-600 text-center">Activa un usuario por teléfono. El usuario debe existir previamente.</span>
          </div>
          <div class="flex flex-col items-center p-3 rounded-xl bg-neutral-50 border border-neutral-200 shadow-sm">
            <span class="px-2 py-1 rounded text-xs font-mono bg-neutral-200 text-neutral-700 border border-neutral-300 mb-1">F9</span>
            <span class="font-semibold text-sm text-neutral-800 mb-1">Desactivar</span>
            <span class="text-xs text-neutral-600 text-center">Desactiva un usuario por teléfono. El usuario debe existir previamente.</span>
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
          class={`flex items-center gap-3 px-6 py-3 text-2xl rounded-t focus:outline-none transition-colors border-b-4 font-semibold shadow-sm ${selectedTab === "activate" ? "bg-purple-700 text-white border-purple-700" : "bg-transparent text-neutral-500 border-transparent"}`}
          on:click={() => (selectedTab = "activate")}
        >
          <UserUp className="w-8 h-8" />
          <span>Activar usuario</span>
          <span
            class={`ml-3 px-2 py-1 rounded text-xs font-mono shadow ${selectedTab === "activate" ? "bg-purple-900 text-white" : "bg-gray-200 text-gray-700"}`}
            >F8</span
          >
        </button>
        <button
          class={`flex items-center gap-3 px-6 py-3 text-2xl rounded-t focus:outline-none transition-colors border-b-4 font-semibold shadow-sm ${selectedTab === "deactivate" ? "bg-yellow-400 text-white border-yellow-500" : "bg-transparent text-neutral-500 border-transparent"}`}
          on:click={() => (selectedTab = "deactivate")}
        >
          <UserDown className="w-8 h-8" />
          <span>Desactivar usuario</span>
          <span
            class={`ml-3 px-2 py-1 rounded text-xs font-mono shadow ${selectedTab === "deactivate" ? "bg-yellow-600 text-white" : "bg-gray-200 text-gray-700"}`}
            >F9</span
          >
        </button>
      </div>

      {#if selectedTab === "activate"}
        <form
          class="p-8 border border-neutral-300 rounded-2xl bg-white/80 backdrop-blur text-xl flex flex-col gap-6 items-center w-full shadow-md"
          on:submit|preventDefault={handleActivate}
        >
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
              bind:this={codeInputRef}
              autofocus
            />
          </div>
          <button
            type="submit"
            class="mt-4 px-6 py-3 bg-purple-700 text-white rounded-xl text-xl font-bold shadow hover:bg-purple-800 transition-colors duration-200 focus:outline-none focus:ring-2 focus:ring-purple-400 flex items-center gap-2"
          >
            Activar
            <span
              class="ml-3 px-2 py-1 rounded text-xs font-mono shadow bg-purple-900 text-white"
              >F12</span
            >
          </button>
        </form>
      {:else if selectedTab === "deactivate"}
        <form
          class="p-8 border border-neutral-300 rounded-2xl bg-white/80 backdrop-blur text-xl flex flex-col gap-6 items-center w-full shadow-md"
          on:submit|preventDefault={handleDeactivate}
        >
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
              bind:this={codeInputRef}
              autofocus
            />
          </div>
          <button
            type="submit"
            class="mt-4 px-6 py-3 bg-yellow-500 text-white rounded-xl text-xl font-bold shadow hover:bg-yellow-600 transition-colors duration-200 focus:outline-none focus:ring-2 focus:ring-purple-400 flex items-center gap-2"
          >
            Desactivar
            <span
              class="ml-3 px-2 py-1 rounded text-xs font-mono shadow bg-yellow-600 text-white"
              >F12</span
            >
          </button>
        </form>
      {/if}
      <!-- Diálogo de confirmación de usuario, disponible para ambos flujos -->
      <UserDialog
        open={dialogOpen}
        user={dialogUser}
        onCancel={handleDialogCancel}
        onConfirm={handleDialogConfirm}
      />
    </div>
  </div>
  <!-- Columna derecha: tabla de usuarios -->
  <div class="right-col">
    <div class="table-box w-full h-full p-8 border border-neutral-300 rounded-2xl bg-white/80 backdrop-blur shadow-md flex flex-col items-center justify-center" style="min-height: 400px;">
      <h2 class="text-xl font-bold text-neutral-700 mb-4">Usuarios</h2>
  <UsersTable />
    </div>
  </div>
</div>
