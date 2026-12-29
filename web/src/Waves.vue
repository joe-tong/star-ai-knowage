<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'

const field = ref<SVGSVGElement>()
const visible = ref(false)
let observer: IntersectionObserver | undefined
onMounted(() => {
  if (!field.value || !('IntersectionObserver' in window)) return
  observer = new IntersectionObserver(([entry]) => {
    visible.value = entry.isIntersecting
  })
  observer.observe(field.value)
})
onUnmounted(() => observer?.disconnect())
</script>

<template>
 <picture aria-hidden="true">
  <source media="(max-width:650px)" srcset="/wave390.webp">
  <img class="wave" alt="" src="/wave1440.webp" fetchpriority="low">
 </picture>
 <svg ref="field" class="wave particles" :class="{visible}" aria-hidden="true"
      focusable="false" viewBox="0 0 1440 660" preserveAspectRatio="none"
      fill="none" stroke-linecap="round">
  <g class="swell" stroke="#196eff" stroke-width="3.1" stroke-dasharray=".01 13 .01 8 .01 21">
   <path d="M-80 154 C220 620 358 83 595 508 M895 620 C1100 314 1140 165 1510 269"/>
   <path d="M-80 232 C202 574 392 162 619 616 M778 720 C1010 616 1060 122 1530 312"/>
  </g>
  <g class="spray" stroke="#3797ff" stroke-width="4" stroke-dasharray=".01 32 .01 13 .01 61 .01 28">
   <path d="M-60 205 C182 476 368 128 571 491 M812 688 C1100 593 1030 78 1520 233"/>
   <path d="M-80 290 Q150 555 304 400 T632 709 M876 680 C1232 431 1123 274 1510 335"/>
  </g>
 </svg>
</template>

<style scoped>
.particles { pointer-events:none; overflow:hidden }
.swell,.spray { opacity:.44; animation:drift 9s ease-in-out infinite alternate paused }
.spray { opacity:.62; animation-duration:6.5s; animation-direction:alternate-reverse }
@media (prefers-reduced-motion:no-preference) {
 .visible g { animation-play-state:running }
}
@keyframes drift {
 from { transform:translate(-20px,12px) }
 to { transform:translate(26px,-15px) }
}
@media (max-width:650px) {
 .particles path { vector-effect:non-scaling-stroke; stroke-width:2.2 }
}
</style>
