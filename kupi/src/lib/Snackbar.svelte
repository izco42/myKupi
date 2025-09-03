<script lang="ts">
  import { onDestroy } from 'svelte';

  export let text: string = '';
  export let color: string = 'green'; // Ejemplo: 'green', 'red', 'blue', etc.
  export let show: boolean = false;
  export let duration: number = 3000;

  let visible = false;
  let timer: ReturnType<typeof setTimeout> | null = null;

  $: {
    if (show) {
      visible = true;
      if (timer) clearTimeout(timer);
      timer = setTimeout(() => {
        visible = false;
      }, duration);
    }
  }

  onDestroy(() => {
    if (timer) clearTimeout(timer);
  });
</script>

{#if visible}
  <div class="snackbar" style="background-color: {color};">
    {text}
  </div>
{/if}

<style>
.snackbar {
  position: fixed;
  bottom: 2rem;
  left: 50%;
  transform: translateX(-50%);
  padding: 1rem 2rem;
  color: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.2);
  font-size: 1rem;
  z-index: 1000;
  transition: opacity 0.3s;
  opacity: 0.95;
}
</style>
