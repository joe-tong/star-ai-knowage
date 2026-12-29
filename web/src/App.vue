<script setup lang="ts">
import {ref,defineAsyncComponent,onMounted,nextTick} from 'vue'
import {ArrowRight,ArrowUpRight,ChevronDown,ChevronRight,Menu,X,MessageCircle,Play,Sun,Moon,BookOpen,Monitor,SlidersHorizontal,ShieldCheck,Sparkles,Download} from 'lucide-vue-next'
import Waves from './Waves.vue'
import Show from './Show.vue'
import './style.css'
const Docs=defineAsyncComponent(()=>import('./Docs.vue'))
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
<header class="nav"><div><a class="logo" href="/"><img src="/star.svg" alt="">Star AI</a>
<nav :class="{open:menu}" @click="menu=false"><div class="dropdown" @click.stop @mouseenter="!menu&&(drop=true)" @mouseleave="drop=false">
<button @click="drop=menu?!drop:true" :aria-expanded="drop">产品 <ChevronDown :size="15"/></button>
<div v-if="drop" @click="menu=drop=false"><a href="/#knowledge">企业知识库</a><a href="/#workplace">员工工作台</a><a href="/#governance">组织管理</a></div></div>
<a href="/ai-employee">AI 员工</a><a href="/#pricing">定价</a><a href="/docs/zh/">文档</a><a href="/download">下载</a></nav>
<div class="actions"><button aria-label="切换主题" @click="theme"><Sun v-if="dark"/><Moon v-else/></button><button class="contact" @click="consult">联系咨询</button><a class="primary" :href="client">免费体验 <ArrowUpRight/></a><button class="mobile" aria-label="导航菜单" :aria-expanded="menu" @click="menu=!menu"><X v-if="menu"/><Menu v-else/></button></div></div></header>
<Docs v-if="docs"/>
<main v-else class="landing">
<template v-if="download"><section class="block"><Download color="#245bff" size="40"/><h1>下载中心</h1><p>当前提供浏览器体验版，桌面安装包暂未发布。</p><a class="primary" :href="client">打开网页版 <ArrowUpRight/></a><a class="secondary" href="/Star-AI-sample.txt" download>下载示例资料 <Download/></a></section></template>
<template v-else>
<div class="hero" id="product"><Waves/>
<div class="intro"><a class="badge" :href="ai?client:'/ai-employee'"><Sparkles size="15" fill="currentColor"/>{{ai?'探索七种工作场景':'体验全新 AI 员工'}} <ChevronRight size="15"/></a>
<h1 v-if="!ai">让企业知识<span>触手可及</span></h1><h1 v-else>认识你的<span> AI 员工</span></h1>
<p>{{ai?'从报表分析到差旅问答，挑一个真实工作场景试试看。':'连接团队文档与业务经验，让每一次提问都有据可查。'}}</p>
<div><a class="primary" :href="ai?'#workplace':client">立即体验 <ArrowRight/></a><a class="secondary" href="#knowledge"><Play fill="currentColor"/>查看演示</a></div></div>
<div id="knowledge" aria-label="示例知识库"><Show v-if="!ai"/><div class="agentPanel" v-else>
<div class="choices"><button v-for="(task,i) in tasks" :aria-pressed="choice===i" @click="choice=i">{{task[0]}}</button></div>
<article aria-live="polite"><small>示例资料　{{tasks[choice][3]}}</small><h2>{{tasks[choice][1]}}</h2><p>{{tasks[choice][2]}}</p>
<a class="primary" :href="client+'?case='+choice">进入工作台 <ArrowRight/></a></article></div></div>
<small class="note">交互演示 · 使用内置示例资料与回答</small></div>
<section class="block" id="workplace"><em>AI 员工</em><h2>从一个问题开始</h2><div class="choices"><a v-for="(item,i) in examples" :href="client+'?case='+i">{{item}} <ArrowUpRight :size="15"/></a></div>
<div class="tiles" id="governance"><a v-for="t in tabs" :href="String(t[3])"><component :is="t[2]" color="#245bff" size="29"/><h3>{{t[0]}}</h3><p>{{t[1]}}</p><b>打开演示 <ArrowRight size="16"/></b></a></div></section>
<section id="pricing" class="block price"><em>方案与定价</em><h2>选择适合团队的方案</h2><p>以下为方案示意，正式报价尚未公布。</p>
<div class="tiles"><article v-for="(name,i) in ['个人','团队','企业','私有化']"><h3>{{name}}</h3><p>{{['个人文档问答','跨部门共享知识','分组授权与用量管理','独立环境与部署评估'][i]}}</p><a v-if="!i" :href="client">免费体验 →</a><button v-else @click="consult">咨询方案 →</button></article></div><a href="/docs/zh/pricing/">查看方案对比 →</a></section>
</template>
<footer><a href="/">Star AI</a><a href="/docs/zh/quickstart/">快速上手</a><button @click="consult">联系咨询</button></footer></main>
<button class="bubble" aria-label="咨询" @click="consult"><MessageCircle/></button>
<dialog ref="dialog" aria-label="咨询需求" @click.self="dialog?.close()"><div><button style="float:right" aria-label="关闭" @click="dialog?.close()"><X/></button><h2>整理咨询需求</h2><p>当前演示仅支持下载需求草稿。内容仅保存在你的设备上，不会发送给销售人员。</p><textarea aria-label="咨询内容" v-model="draft" placeholder="团队规模、使用场景、希望解决的问题…" maxlength="2000"></textarea><button class="primary" :disabled="!draft.trim()" @click="save">下载草稿 <Download/></button></div></dialog>
</div></template>
