<script setup lang="ts">
import {ref,computed} from 'vue'
import {Library,Headphones,Users,ChartColumn,Code2,ArrowRight,ChevronDown,Check,FileText} from 'lucide-vue-next'
const emit=defineEmits<{experience:[panelIndex:number,scenarioIndex:number]}>()
const stories=[
 {label:'企业知识沉淀',icon:Library,title:'让制度问答有据可查',body:'把分散在员工手册和休假管理办法里的规定整理到一起。遇到年假问题，先看适用条件，再打开引用核对原文。',question:'累计工作 12 年，有几天年假？',source:'员工手册 2025 版 · 休假管理办法',lines:['满 1 年至未满 10 年　5 天','满 10 年至未满 20 年　10 天','满 20 年　15 天'],panel:0,scene:0,action:'查看年假问答'},
 {label:'客服',icon:Headphones,title:'对照两种回复，挑出合适的语气',body:'客户想知道团队知识库有什么用。用同一份产品简报，分别写一句简短介绍和一个具体例子，供客服人员选择。',question:'团队知识库能给新人带来什么？',source:'产品简报.md',lines:['简明版　让每个答案都有出处，让每次积累都能复用。','场景版　新人第一次提问，也能找到前辈验证过的方法。'],panel:1,scene:2,action:'体验多模型对话'},
 {label:'人事',icon:Users,title:'把差旅制度变成报销清单',body:'出差结束后，员工需要在规定时间内提交报销申请。通过示例制度查看期限和材料，减少来回确认。',question:'出差结束后 10 个工作日内，要交什么？',source:'员工差旅制度.pdf · 第 4 条',lines:['出差审批单','行程单','合规发票'],panel:1,scene:1,action:'体验制度查询'},
 {label:'销售',icon:ChartColumn,title:'找到销售增长的主要来源',body:'对照两个月的渠道数据，直营增加 10 万元，电商增加 3 万元，分销减少 2 万元。下一步可以重点核对直营渠道的获客成本。',question:'10 月各渠道销售额如何？（万元）',source:'渠道销售数据.csv',lines:['直营','电商','分销'],panel:1,scene:0,action:'体验销售复盘'},
 {label:'研发',icon:Code2,title:'让业务口径和代码保持一致',body:'从销售环比的指标定义出发，写出计算函数，再用样例检查结果。上期为零时单独处理，避免除零错误。',question:'如何计算销售额环比增长率？',source:'指标定义.md · JavaScript',lines:['function growth(now, prev) {','  if (prev === 0) return null','  return (now - prev) / prev','}','growth(50, 40)  // 0.25'],panel:1,scene:5,action:'体验代码助手'}
]
const faq=[
 ['可以用自己的企业资料试用吗？','这里的演示只读取内置示例。请勿输入客户信息、内部文件或账号凭据。'],
 ['怎样核对知识问答的答案？','打开知识问答中的引用资料，查看对应的示例条款。处理实际业务时，请以组织发布的最新文件为准。'],
 ['工作台会调用真实模型或创建定时任务吗？','工作台使用预设结果，定时任务只显示计划预览。刷新页面会清空本次演示对话。']
]
const active=ref(0)
const item=computed(()=>stories[active.value]!)
const sales=[50,33,18]
</script>
<template>
<section class="block stories" id="stories">
 <em>团队场景</em><h2>看看不同团队怎样使用 Star AI</h2>
 <div class="picks" role="group" aria-label="选择团队场景">
  <button v-for="(s,i) in stories" :key="s.label" :aria-pressed="active===i" @click="active=i"><component :is="s.icon" :size="17"/>{{s.label}}</button>
 </div>
 <div class="story" :key="active" aria-live="polite">
  <div class="copy"><h3>{{item.title}}</h3><p>{{item.body}}</p>
   <button @click="emit('experience',item.panel,item.scene)">{{item.action}}<ArrowRight :size="17"/></button>
  </div>
  <div class="sample">
   <small><component :is="item.icon" :size="17"/>{{item.label}} · 示例数据</small>
   <strong>{{item.question}}</strong>
   <pre v-if="active===4">{{item.lines.join('\n')}}</pre>
   <template v-else>
    <div v-for="(line,i) in item.lines" :key="line" class="row" :class="{chosen:active===0&&i===1}" :style="{animationDelay:i*65+'ms'}">
     <Check v-if="active===2" :size="16"/>{{line}}
     <template v-if="active===3"><span><i :style="{width:sales[i]*2+'%'}"></i></span>{{sales[i]}}</template>
    </div>
   </template>
   <footer><FileText :size="14"/>{{item.source}}</footer>
  </div>
 </div>
 <div class="questions"><h3>常见问题</h3>
  <details v-for="[q,a] in faq" :key="q"><summary>{{q}}<ChevronDown :size="18"/></summary><p>{{a}}</p></details>
 </div>
</section>
</template>
<style scoped>
.stories{scroll-margin-top:90px}
.picks,.picks button,.copy button,.sample small,.sample footer,.row,summary{display:flex;align-items:center;gap:9px}
.picks{justify-content:center;flex-wrap:wrap;margin:30px auto}
.picks button,.copy button{font:inherit;font-size:15px;border:1px solid #dce4f3;border-radius:30px;background:white;color:#41526e;padding:10px 18px;cursor:pointer}
.picks button:hover{border-color:#245bff}
.picks button[aria-pressed=true],.copy button{background:#245bff;border-color:#245bff;color:white}
.story{display:grid;grid-template-columns:1fr 1.12fr;align-items:center;gap:6%;padding:5%;border-radius:26px;background:linear-gradient(118deg,#f7faff,#e6efff);text-align:left;color:#122341;animation:appear .28s ease both}
.story>*{min-width:0}
.stories h3{font-size:clamp(23px,2.2vw,32px);margin:0;line-height:1.4}
.story p,.questions p{line-height:1.9;font-size:16px;margin:16px 0 26px;color:#52647d}
.copy button:hover{background:#1648d8}
.sample{padding:26px;background:white;border-radius:18px;box-shadow:0 15px 42px #376dc316;min-height:306px;display:flex;flex-direction:column}
.sample small{font-size:13px;color:#245bff}
.sample strong{margin:18px 0 12px;font-size:17px}
.row{border-radius:7px;padding:7px 10px;line-height:1.6;font-size:14px;color:#344866;animation:appear .32s both}
.row.chosen{background:#edf4ff;color:#245bff;font-weight:600}
.row span{height:10px;flex:1;border-radius:6px;background:#edf3ff}
.row i{display:block;height:100%;border-radius:6px;background:linear-gradient(90deg,#245bff,#68acff)}
.sample pre{white-space:pre-wrap;font:14px/1.65 monospace;color:#2347af;margin:0;overflow-wrap:anywhere}
.sample footer{margin-top:auto;padding:16px 0 0;color:#5c6e88;font-size:12px;background:none}
.sample svg,summary svg{flex-shrink:0}
.questions{max-width:820px;margin:68px auto 0;text-align:left}
.questions h3{text-align:center;margin-bottom:22px}
.questions details{border-bottom:1px solid #dce4f3}
.questions summary{justify-content:space-between;padding:20px 0;cursor:pointer;list-style:none;font-weight:600}
summary::-webkit-details-marker{display:none}
details[open] svg{transform:rotate(180deg)}
.questions p{margin-top:0;color:inherit;opacity:.82}
@keyframes appear{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
@media(max-width:760px){.story{grid-template-columns:100%;gap:24px;padding:22px 14px}.picks{gap:6px}.picks button{font-size:13px;padding:9px 12px}.sample{padding:16px;min-height:0}.row{padding:6px 2px}.copy p{font-size:15px}.questions{margin-top:42px}}
@media(prefers-reduced-motion:reduce){.story,.row{animation:none}}
</style>
