<script setup lang="ts">
import {ref,defineAsyncComponent,onMounted,nextTick} from 'vue'
import {ArrowRight,ArrowUpRight,ChevronDown,ChevronRight,Menu,X,MessageCircle,Play,Sun,Moon,BookOpen,Monitor,SlidersHorizontal,ShieldCheck,Sparkles,Download} from 'lucide-vue-next'
import Waves from './Waves.vue'
import Show from './Show.vue'
import './style.css'
import './motion.css'
import Stories from './Stories.vue'
import {onUnmounted} from 'vue'
const raised=ref(false)
function checkScroll(){raised.value=window.scrollY>18}
let io:IntersectionObserver|undefined
onMounted(()=>{
 checkScroll()
 window.addEventListener('scroll',checkScroll,{passive:true})
 io=new IntersectionObserver(entries=>{
  for(const e of entries)if(e.isIntersecting){
   e.target.classList.add('revealed')
   io?.unobserve(e.target)
  }
 },{rootMargin:'0px 0px -4%'})
 document.querySelectorAll('#scenarios,.stories,#pricing,.questions').forEach(el=>io?.observe(el))
})
onUnmounted(()=>{io?.disconnect();window.removeEventListener('scroll',checkScroll)})
import Docs from './Docs.vue'
import Workbench from './Workbench.vue'
import Console from './Console.vue'
import {watch} from 'vue'
import {useRoute,useRouter} from 'vue-router'
const route=useRoute(), router=useRouter()
const desk=ref<InstanceType<typeof Workbench>>()
const panel=ref(0), scenario=ref(0)
const knowledgeDemo=ref<InstanceType<typeof Show>>()
const anchors=['knowledge','workplace','models','governance']
watch(()=>route.hash,hash=>{
 const i=anchors.indexOf(hash.slice(1))
 if(i>=0)panel.value=i
},{immediate:true})
function experience(mode:number,n?:number,link=false){
 panel.value=mode
 if(mode===0 && n!==undefined)knowledgeDemo.value?.switchTo(n)
 else if(mode===1 && n!==undefined){
  scenario.value=n
  if(desk.value?.mode!==n)desk.value?.select(n)
 }
 if(!link && route.hash!=='#'+anchors[mode])router.replace({hash:'#'+anchors[mode],query:route.query})
 if(!link && route.hash==='#'+anchors[mode])nextTick(()=>document.getElementById('knowledge')?.scrollIntoView({block:'start',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'}))
}

const path=location.pathname,docs=path.startsWith('/docs'),ai=path.startsWith('/ai-employee'),download=path.startsWith('/download')
const menu=ref(false),drop=ref(false),dialog=ref<HTMLDialogElement>(),draft=ref(''),dark=ref(localStorage.getItem('star-theme')==='night')
const demo='/enterprise-content/',client=demo+'client-demo.html'
const choice=ref(0)
const tasks=[
 ['经营分析','三个渠道中，哪些在增长？','直营增长 25%，电商增长 10%，分销下降 10%。建议先复核分销库存。','渠道销售数据.csv'],
 ['差旅问答','出差后几天内需要报销？','请在出差结束后 10 个工作日内提交审批单、行程单和合规发票。','员工差旅制度.pdf'],
 ['文案对比','给知识库写一句发布文案。','简明版 · 让每个答案都有出处，让每次积累都能复用。','产品简报.md']]
const examples=['工作助手','知识库问答','多模型对话','翻译','绘图','代码','定时任务']
const tabs=[['员工工作台','从销售数据中找出增长最快的渠道，生成月度复盘。',Monitor,client],['模型管理','查看模型目录，体验按团队配置可用模型。',SlidersHorizontal,demo+'models-demo.html'],['组织管理','调整示例分组权限，查看用量与成员排行。',ShieldCheck,demo+'admin-demo.html']]
function consult(){menu.value=false;drop.value=false;dialog.value?.showModal()}
function save(){
const url=URL.createObjectURL(new Blob([draft.value],{type:'text/plain'}));const a=document.createElement('a');a.href=url;a.download='Star AI 咨询需求.txt';a.click();setTimeout(()=>URL.revokeObjectURL(url),500)
}
function theme(){dark.value=!dark.value;localStorage.setItem('star-theme',dark.value?'night':'day')}
onMounted(()=>{const modal=new URLSearchParams(location.search).get('enterprise-modal');if(modal==='contact')consult();if(!docs)document.getElementById(modal==='pricing'?'pricing':location.hash.slice(1))?.scrollIntoView()})
</script>
<template><div class="site" :class="{night:dark}" @keydown.esc="menu=drop=false" @click="drop=false">
<header class="nav" :class="{raised}"><div><RouterLink class="logo" to="/"><img src="/star.svg" alt="">Star AI</RouterLink>
<nav :class="{open:menu}" @click="menu=false"><div class="dropdown" @click.stop @mouseenter="!menu&&(drop=true)" @mouseleave="drop=false">
<button @click="drop=menu?!drop:true" :aria-expanded="drop">产品 <ChevronDown :size="15"/></button>
<div v-if="drop" @click="menu=drop=false"><RouterLink to="/#knowledge">企业知识库</RouterLink><RouterLink to="/#workplace">员工工作台</RouterLink><RouterLink to="/#governance">组织管理</RouterLink><RouterLink to="/#stories">团队场景</RouterLink></div></div>
<RouterLink to="/ai-employee">AI 员工</RouterLink><RouterLink to="/#pricing">定价</RouterLink><RouterLink to="/docs/zh/">文档</RouterLink><RouterLink to="/download">下载</RouterLink></nav>
<div class="actions"><button aria-label="切换主题" @click="theme"><Sun v-if="dark"/><Moon v-else/></button><button class="contact" @click="consult">联系咨询</button><RouterLink class="primary" to="/#workplace" @click="experience(1,undefined,true)">免费体验 <ArrowUpRight/></RouterLink><button class="mobile" aria-label="导航菜单" :aria-expanded="menu" @click="menu=!menu"><X v-if="menu"/><Menu v-else/></button></div></div></header>
<Docs v-if="docs"/>
<main v-else class="landing">
<template v-if="download"><section class="block"><Download color="#245bff" size="40"/><h1>下载中心</h1><p>当前提供浏览器体验版，桌面安装包暂未发布。</p><RouterLink class="primary" :to="client">打开网页版 <ArrowUpRight/></RouterLink><a class="secondary" href="/Star-AI-sample.txt" download>下载示例资料 <Download/></a></section></template>
<template v-else>
<div class="hero" id="product"><Waves/>
<div class="heroIntro"><RouterLink class="badge" :to="ai?'#workplace':'/ai-employee'"><Sparkles size="15" fill="currentColor"/>{{ai?'探索七种工作场景':'体验全新 AI 员工'}} <ChevronRight size="15"/></RouterLink>
<h1 v-if="!ai">让企业知识<span>触手可及</span></h1><h1 v-else>认识你的<span> AI 员工</span></h1>
<p>{{ai?'从报表分析到差旅问答，挑一个真实工作场景试试看。':'连接团队文档与业务经验，让每一次提问都有据可查。'}}</p>
<div><RouterLink class="primary" to="#workplace" @click="experience(1,undefined,true)">立即体验 <ArrowRight/></RouterLink><RouterLink class="secondary" to="#knowledge" @click="experience(0,undefined,true)"><Play fill="currentColor"/>查看演示</RouterLink></div></div>
<div id="knowledge" aria-label="示例知识库"><div class="switcher" :style="{'--panel':panel}" aria-label="产品体验">
<button v-for="(label,i) in [ai?'任务示例':'知识问答','员工工作台','模型管理','组织管理']" :aria-pressed="panel===i" @click="experience(i)">{{label}}</button>
</div>
<div v-show="panel===0"><Show ref="knowledgeDemo" v-if="!ai"/><div class="agentPanel" v-else>
<div class="choices"><button v-for="(task,i) in tasks" :aria-pressed="choice===i" @click="choice=i">{{task[0]}}</button></div>
<article aria-live="polite"><small>示例资料　{{tasks[choice][3]}}</small><h2>{{tasks[choice][1]}}</h2><p>{{tasks[choice][2]}}</p>
<button class="primary" @click="experience(1,choice)">进入工作台 <ArrowRight/></button></article></div></div>
<div v-show="panel" class="play">
<div class="surface" v-show="panel===1"><Workbench ref="desk" inline :scenario="scenario"/></div>
<div class="surface" v-for="(mode,i) in ['models','admin']" :key="mode" v-show="panel===i+2"><Console inline :mode="mode"/></div>
</div>
<RouterLink v-if="panel" class="expand" :to="String(tabs[panel-1][3])+(panel===1?'?case='+(desk?.mode??scenario):'')">独立打开 <ArrowUpRight :size="15"/></RouterLink>
</div>
<small class="note">交互演示 · 使用内置示例资料与回答</small></div>
<section class="block" id="scenarios"><em>AI 员工</em><h2>从一个问题开始</h2><div class="choices"><button v-for="(item,i) in examples" @click="experience(1,i)">{{item}}</button></div>
<div class="tiles" id="modules"><button v-for="(t,i) in tabs" @click="experience(i+1)"><component :is="t[2]" color="#245bff" size="29"/><h3>{{t[0]}}</h3><p>{{t[1]}}</p><b>在页面内体验 <ArrowRight size="16"/></b></button></div></section>
<Stories v-if="!ai" @experience="experience"/>
<section id="pricing" class="block price"><em>方案与定价</em><h2>选择适合团队的方案</h2><p>以下为方案示意，正式报价尚未公布。</p>
<div class="tiles"><article v-for="(name,i) in ['个人','团队','企业','私有化']"><h3>{{name}}</h3><p>{{['个人文档问答','跨部门共享知识','分组授权与用量管理','独立环境与部署评估'][i]}}</p><RouterLink v-if="!i" to="/#workplace" @click="experience(1,undefined,true)">免费体验 →</RouterLink><button v-else @click="consult">咨询方案 →</button></article></div><RouterLink to="/docs/zh/pricing/">查看方案对比 →</RouterLink></section>
</template>
<footer><RouterLink to="/">Star AI</RouterLink><RouterLink to="/docs/zh/quickstart/">快速上手</RouterLink><button @click="consult">联系咨询</button></footer></main>
<button class="bubble" aria-label="咨询" @click="consult"><MessageCircle/></button>
<dialog ref="dialog" aria-label="咨询需求" @click.self="dialog?.close()"><div><button style="float:right" aria-label="关闭" @click="dialog?.close()"><X/></button><h2>整理咨询需求</h2><p>当前演示仅支持下载需求草稿。内容仅保存在你的设备上，不会发送给销售人员。</p><textarea aria-label="咨询内容" v-model="draft" placeholder="团队规模、使用场景、希望解决的问题…" maxlength="2000"></textarea><button class="primary" :disabled="!draft.trim()" @click="save">下载草稿 <Download/></button></div></dialog>
</div></template>
