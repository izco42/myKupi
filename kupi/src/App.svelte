<script lang="ts">
  import NavBar from './lib/NavBar.svelte';
  import Router from 'svelte-spa-router';
  import Coupons from './pages/Coupons.svelte';
  import Tickets from './pages/Tickets.svelte';
  import Clientes from './pages/Clientes.svelte';
  import Metrics from './pages/Metrics.svelte';

  const routes = {
    '/': Coupons,
    '/tickets': Tickets,
    '/clientes': Clientes,
    '/metrics': Metrics
  };
</script>


<NavBar />

<main>
  <Router {routes} />
</main>

<style>
  /* ...existing code... */
</style>
