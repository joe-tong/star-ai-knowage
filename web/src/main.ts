import {createApp,h,nextTick} from 'vue'
import {createRouter,createWebHistory,RouterView} from 'vue-router'
import App from './App.vue'
import Workbench from './Workbench.vue'
import Console from './Console.vue'

const router=createRouter({
 history:createWebHistory(),
 routes:[
  {path:'/enterprise-content/client-demo.html',component:Workbench,props:r=>({scenario:Number(r.query.case)||0}),meta:{title:'员工工作台'}},
  ...['models','admin'].map((mode,i)=>({path:'/enterprise-content/'+mode+'-demo.html',component:Console,props:{mode},meta:{title:i?'组织管理':'模型管理'}})),
  {path:'/:pathMatch(.*)*',component:App}
 ],
 async scrollBehavior(to,from,saved){
  await nextTick()
  if(saved)return saved
  const id=to.hash.slice(1)
  const element=document.getElementById(['workplace','governance','models'].includes(id)?'knowledge':id)
  if(element)return {el:element,top:86,behavior:from.path===to.path && from.matched.length && !matchMedia('(prefers-reduced-motion: reduce)').matches?'smooth':'auto'}
  return {top:0}
 }
})
router.afterEach(to=>nextTick(()=>{
 const name=to.meta.title || document.querySelector('.docs h1')?.textContent ||
 (to.path.startsWith('/download')?'下载中心':to.path.startsWith('/ai-employee')?'AI 员工':'企业知识库与智能助手')
 document.title=name+' · Star AI'
}))
createApp({render:()=>h(RouterView,null,{default:({Component,route}:any)=>Component&&h(Component,{key:route.path+'?'+JSON.stringify(route.query)})})}).use(router).mount('#app')
