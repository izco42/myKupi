<script lang="ts">
  import NavBar from './lib/NavBar.svelte';
  import Router from 'svelte-spa-router';
  import Coupons from './pages/Coupons.svelte';
  import Pagina1 from './pages/Pagina1.svelte';
  import Pagina2 from './pages/Pagina2.svelte';

  const routes = {
    '/': Coupons,
    '/pagina1': Pagina1,
    '/pagina2': Pagina2
  };
</script>


<NavBar />

<main>
  <Router {routes} />
</main>

<style>
  /* ...existing code... */
</style>
