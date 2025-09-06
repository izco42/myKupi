<!-- // Importamos 'location' y 'push' desde svelte-spa-router:
  // - location: es una store reactiva que contiene la ruta actual (ejemplo: '/tickets').
  // - push: es una función que nos permite navegar a otra ruta programáticamente. -->

<script lang="ts">
  import { onMount, onDestroy } from "svelte";
  import { location, push } from "svelte-spa-router";
  export let navScale = 1;
  import User from "../assets/User.svelte";
  import Ticket from "../assets/Ticket.svelte";
  import Coupon from "../assets/Coupon.svelte";
  import ChartPie from "../assets/ChartPie.svelte";

  // Svelte tiene una sintaxis reactiva con el prefijo $:
  // Esto significa que cada vez que cambie $location, la variable 'current' se actualizará automáticamente.
  $: current = $location;

  // Listener global para teclas F1, F2, F3, F10
  function handleKeydown(e: KeyboardEvent) {
    if (e.key === "F1") {
      e.preventDefault();
      push("/");
    } else if (e.key === "F2") {
      e.preventDefault();
      push("/tickets");
    } else if (e.key === "F3") {
      e.preventDefault();
      push("/clientes");
    } else if (e.key === "F10") {
      e.preventDefault();
      push("/metrics");
    }
  }

  onMount(() => {
    window.addEventListener("keydown", handleKeydown);
  });
  onDestroy(() => {
    window.removeEventListener("keydown", handleKeydown);
  });
</script>

<nav
  class="btn-group preset-outlined-surface-200-800 flex flex-col p-2 items-start w-auto navbar-box"
  style="transform: scale({navScale});"
>
  <button
    type="button"
    class="btn grid grid-cols-[1fr_auto] items-center w-full {current === '/' ? 'bg-secondary-500 text-white' : 'hover:preset-tonal'}"
    on:click={() => push("/")}
  >
    <div class="flex items-center min-w-[110px]">
      <Coupon className={`w-5 h-5 mr-2 ${current === "/" ? "text-white" : ""}`} />
      Cupones
    </div>
    <span class="ml-2 px-2 py-1 rounded text-xs font-mono bg-gray-200 text-gray-700 {current === '/' ? 'bg-secondary-700 text-white' : ''}">F1</span>
  </button>

  <button
    type="button"
    class="btn grid grid-cols-[1fr_auto] items-center w-full {current === '/tickets' ? 'bg-secondary-500 text-white' : 'hover:preset-tonal'}"
    on:click={() => push("/tickets")}
  >
    <div class="flex items-center min-w-[110px]">
      <Ticket className={`w-5 h-5 mr-2 ${current === "/tickets" ? "text-white" : ""}`} />
      Tickets
    </div>
    <span class="ml-2 px-2 py-1 rounded text-xs font-mono bg-gray-200 text-gray-700 {current === '/tickets' ? 'bg-secondary-700 text-white' : ''}">F2</span>
  </button>

  <button
    type="button"
    class="btn grid grid-cols-[1fr_auto] items-center w-full {current === '/clientes' ? 'bg-secondary-500 text-white' : 'hover:preset-tonal'}"
    on:click={() => push("/clientes")}
  >
    <div class="flex items-center min-w-[110px]">
      <User className={`w-5 h-5 mr-2 ${current === "/clientes" ? "text-white" : ""}`} />
      Clientes
    </div>
    <span class="ml-2 px-2 py-1 rounded text-xs font-mono bg-gray-200 text-gray-700 {current === '/clientes' ? 'bg-secondary-700 text-white' : ''}">F3</span>
  </button>


  <button
    type="button"
    class="btn grid grid-cols-[1fr_auto] items-center w-full {current === '/metrics' ? 'bg-secondary-500 text-white' : 'hover:preset-tonal'}"
    on:click={() => push("/metrics")}
  >
    <div class="flex items-center min-w-[110px]">
      <ChartPie className={`w-5 h-5 mr-2 ${current === "/metrics" ? "text-white" : ""}`} />
      Métricas
    </div>
  <span class="ml-2 px-2 py-1 rounded text-xs font-mono bg-gray-200 text-gray-700 {current === '/metrics' ? 'bg-secondary-700 text-white' : ''}">F10</span>
  </button>
</nav>

<style>
  .navbar-box {
    position: fixed;
    left: 1rem;
    top: 45%;
    transform: translateY(-50%);
    margin-left: 1rem;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
    border-radius: 1rem;
    background: var(--surface-2, #fff);
    width: auto;
    min-width: 120px;
    max-width: 220px;
    z-index: 100;
  }
  .btn {
    max-width: 180px;
    justify-content: center;
  }
</style>
