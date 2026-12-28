import {createApp,defineAsyncComponent as lazy,h} from 'vue'
const path=location.pathname
const demo=path.match(/^\/enterprise-content\/(admin|models|client)-demo.html$/)?.[1]
const part=demo==='client'?lazy(()=>import('./Workbench.vue')):demo?lazy(()=>import('./Console.vue')):lazy(()=>import('./App.vue'))
createApp({render:()=>h(part,demo==='client'?{scenario:Number(new URLSearchParams(location.search).get('case'))||0}:demo?{mode:demo}:{})}).mount('#app')
