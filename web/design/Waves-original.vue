<script setup lang="ts">
import {onMounted,onUnmounted,ref} from 'vue'
const canvas=ref<HTMLCanvasElement>()
function paint(){
 const c=canvas.value!,w=c.clientWidth,h=c.clientHeight,r=Math.min(devicePixelRatio,2)
 c.width=w*r;c.height=h*r
 const g=c.getContext('2d')!;g.scale(r,r)
 let seed=353;const rand=()=>((seed=seed*16807%2147483647)/2147483647)
 for(let side=0;side<2;side++){
 g.save();if(side){g.translate(w,0);g.scale(-1,1)}
 const gradient=g.createLinearGradient(0,0,w*.47,0)
 gradient.addColorStop(0,side?'#4166ff':'#438cff');gradient.addColorStop(.47,side?'#6599ff':'#4b6aff');gradient.addColorStop(1,'#9defff00')
 g.strokeStyle=gradient;g.fillStyle=gradient
 function Y(x:number,t:number){return h*(.28+.08*side+.61*x+.14*Math.sin(x*7+side*2.2+t*2.2)+.24*t+.05*Math.cos(t*6+x*7))}
 for(let i=0;i<92;i++){
 const t=i/92;g.globalAlpha=.10+.35*Math.pow(Math.sin(t*9),6);g.lineWidth=.95;g.beginPath()
 for(let j=0;j<=190;j++){let x=j/190;g.lineTo(x*w*.55,Y(x,t))}g.stroke()
 }
 for(let i=0;i<1300;i++){const x=rand(),t=rand(),y=Y(x,t)+(rand()-.5)*rand()*240;g.globalAlpha=rand()*.75;g.beginPath();g.arc(x*w*.52,y,rand()**4*1.35+.3,0,7);g.fill()}
 g.restore()
 }
}
onMounted(()=>{paint();window.addEventListener('resize',paint)})
onUnmounted(()=>window.removeEventListener('resize',paint))
</script>
<template><canvas ref="canvas" aria-hidden="true"/></template>
