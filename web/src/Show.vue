<script setup lang="ts">
import {ref,computed} from 'vue'
import {PanelLeft,Plus,MessageSquare,Library,UsersRound,Clock3,Maximize2,ChevronDown,ArrowUp,Paperclip,Globe,FileText,FileSpreadsheet,Presentation,ChevronRight,BookOpen,Copy,Check} from 'lucide-vue-next'
const idx=ref(0),selected=ref(-1),input=ref(''),asked=ref(''),copied=ref(false)
const cases=[
 ['公司年假政策解读','我们公司的年假制度是怎样的？','根据《员工手册》和《休假管理办法》，公司年假按累计工作年限计算。','年假天数','工作满 1 年未满 10 年，享有 5 天年假；满 10 年未满 20 年，享有 10 天；满 20 年，享有 15 天。','员工手册 2025 版','休假管理办法','员工福利介绍'],
 ['Q3 销售数据分析','第三季度哪个地区增长最快？','华东区增长最快，第三季度销售额较上一季度增长 18%。','区域表现','华南区增长 12%，华北区增长 9%。华东区新增的渠道订单贡献了大部分增量。','季度经营报告','区域销售明细','渠道增长复盘'],
 ['新员工入职流程','新同事入职第一天需要做什么？','先到前台领取访客卡，再前往人事部办理入职。','入职清单','携带身份证和学历证明，签署合同后领取设备，下午参加团队培训。','新人入职指南','入职材料清单','团队培训计划']]
const row=computed(()=>cases[idx.value])
function switchTo(i:number){idx.value=i;selected.value=-1;asked.value='';input.value=''}
function submit(){if(!input.value.trim())return;let q=input.value;let i=/年假|休假/.test(q)?0:/销售|增长/.test(q)?1:/入职|新人/.test(q)?2:-1;switchTo(i<0?0:i);asked.value=q==="new"?"new ":q}
const miss=computed(()=>asked.value&&!/年假|休假|销售|增长|入职|新人/.test(asked.value))
async function copy(){try{await navigator.clipboard.writeText(row.value.slice(2,5).join('\n'));copied.value=true;setTimeout(()=>copied.value=false,1500)}catch{selected.value=0}}
defineExpose({switchTo})
</script>
<template><div class="frame"><div class="window">
<aside><div class="brand"><img src="/star.svg" alt="">Star AI <PanelLeft size="16"/></div>
<button class="new" @click="switchTo(0);asked='new'"><Plus/>新建对话</button>
<RouterLink to="#workplace"><Library/>知识库</RouterLink><RouterLink to="#workplace"><UsersRound/>AI 员工</RouterLink>
<small>最近对话</small><button v-for="(c,i) in cases" :class="{active:i===idx&&asked!=='new'}" @click="switchTo(i)"><MessageSquare/>{{c[0]}}</button></aside>
<div class="middle"><header><button @click="switchTo((idx+1)%3)"><img src="/star.svg" alt="">知识库助手 <ChevronDown/></button><RouterLink to="#workplace" aria-label="全屏体验"><Maximize2/></RouterLink></header>
<div class="chat" :key="idx+asked"><template v-if="asked!=='new'"><div class="q">{{asked||row[1]}}</div><b><img src="/star.svg" alt="">Star AI</b>
<p v-if="miss">当前演示包含年假、销售与入职三个主题，请试试右侧资料相关的问题。</p>
<template v-else><button class="found" @click="selected=0"><BookOpen/>已检索到 3 条相关资料 <ChevronRight/></button><p>{{row[2]}} <button class="cite" @click="selected=0">1</button></p><strong>1. {{row[3]}}</strong><p>{{row[4]}} <button class="cite" @click="selected=1">2</button></p><button @click="copy" aria-label="复制答案"><Check v-if="copied"/><Copy v-else/></button></template></template>
<template v-else><h3>想从知识库中了解什么？</h3><button v-for="(c,i) in cases" @click="switchTo(i)">{{c[1]}}</button></template></div>
<form @submit.prevent="submit"><input v-model="input" aria-label="示例问题" placeholder="试着问问年假、入职或销售情况…"><button aria-label="提问"><ArrowUp/></button></form></div>
<section><b><BookOpen/>引用来源 <small>3</small></b><button v-for="(name,i) in row.slice(5)" @click="selected=selected===i?-1:i"><component :is="[FileText,FileSpreadsheet,Presentation][i]"/><div>{{name}}.{{['pdf','xlsx','pptx'][i]}}<small>{{['企业知识库','团队共享','企业知识库'][i]}}</small></div><ChevronRight/><p v-if="selected===i">{{i===0?row[2]:i===1?row[4]:['请至少提前三个工作日提交休假申请。','渠道合作重点覆盖华东地区。','入职首日 14:00 参加培训。'][idx]}}</p></button></section>
</div></div></template>
<style scoped>
.frame{width:min(1120px,87%);margin:auto;background:#ffffff91;padding:9px;border:1px solid #fff;box-shadow:0 18px 65px #3373d723,0 0 0 1px #aec9ff6b;border-radius:25px;position:relative}
.window{display:grid;grid-template-columns:20% 54% 26%;text-align:left;border-radius:17px;overflow:hidden;background:white;color:#1c2537;font-size:14px;border:1px solid #e1e7ef;min-height:535px}
button,a,b,.brand,header,form{display:flex;align-items:center;gap:10px}button,a{padding:10px;text-align:left;border-radius:8px}button:hover,a:hover,.active{background:#e7efff;color:#1854eb}
aside{background:#f7f9fd;padding:14px;border-right:1px solid #e8edf4}aside>*{width:100%}.brand{font-size:19px;letter-spacing:-.7px;font-weight:700;padding:5px 8px}.brand svg,section button>svg:last-of-type{margin-left:auto;color:#748097}svg{width:17px;height:17px;flex-shrink:0}img{width:23px}.new{margin:21px 0 10px;color:#215cee;background:#e8efff;font-weight:600}small{display:block;color:#56647c;font-size:12px;margin:26px 10px 10px}
.middle{display:flex;flex-direction:column;min-width:0}header{justify-content:space-between;border-bottom:1px solid #eff1f5;padding:8px 14px;font-weight:600}.chat{padding:26px 6% 12px;flex:1;overflow-wrap:anywhere}.q{background:#ecf2ff;border-radius:15px 15px 3px 15px;padding:12px 17px;width:fit-content;margin:0 0 24px auto}.found{color:#2462d8;font-size:13px;padding:12px 0 0}p{line-height:1.85;margin:10px 0}.cite{display:inline;padding:1px 5px;color:#2558c9;background:#eaf1ff;font-size:12px}
form{border:1px solid #dbe1ea;border-radius:16px;margin:0 5% 22px;padding:12px;box-shadow:0 4px 14px #11223308}input{flex:1;min-width:0;border:none;font:inherit}form button{background:#245bff;color:white;border-radius:50%}
section{border-left:1px solid #ebeff4;padding:21px 7%}section b{margin-bottom:22px}section small{margin:5px 0 0}b small{margin:0;background:#eef2fa;padding:2px 6px;border-radius:5px}section button{border:1px solid #e6e9f0;margin-bottom:12px;width:100%;flex-wrap:wrap;font-size:13px;padding:14px 10px;border-radius:11px}section button>svg:first-child{width:29px;height:33px;background:#fff0ed;color:#ed5545;padding:4px;border-radius:5px}section button:nth-child(3)>svg:first-child{background:#e2faef;color:#169b65}section button:nth-child(4)>svg:first-child{background:#fff4dc;color:#de8722}section p{width:100%}
@media(max-width:1050px){.window{grid-template-columns:26% 74%}section{display:none}.window:has(section p) section{display:block;grid-column:1/-1}}
@media(max-width:760px){.window{display:block;font-size:13px;min-height:0}aside{display:none}.frame{width:94%;padding:5px}.chat{padding:18px}.window section{display:block;padding:12px 18px}section b{margin:4px 0 10px}section button{margin-bottom:6px;padding:7px}}
</style>
