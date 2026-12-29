<script setup lang="ts">
import {computed, ref} from 'vue'
import {ArrowLeft,Bot,CircleMinus,Check,Search,Sparkles} from 'lucide-vue-next'
const props=defineProps<{mode:string,inline?:boolean}>()
const isModels=computed(()=>props.mode==='models')
const tabs=['分组权限','用量控制','用量统计','排行榜','AI 员工']
const page=ref(0), note=ref(''), group=ref(0), query=ref('')
const models=ref(['flash','v4-flash','v4-flash-vision-exp','v4-pro'].map((n,i)=>({name:'deepseek/deepseek-'+n,price:i===3?'¥9.86 / 输出 ¥29.56':'¥2.19 / 输出 ¥8.76',enabled:true,checked:false})))
const filtered=computed(()=>models.value.filter(m=>m.name.includes(query.value.trim().toLowerCase())))
const selected=computed(()=>models.value.filter(m=>m.checked))
function bulk(enabled:boolean){selected.value.forEach(m=>{m.enabled=enabled;m.checked=false})}
const teams=ref(['销售团队','产品团队'].map((name,i)=>({name,access:i?[1,2,3]:[0,1,2],domains:'docs.example.com, intranet.example.com',limits:i?[300,1500,5000,9000]:[200,1000,3000,8000],budget:i?5000:3000,spent:i?2070:1344})))
const team=computed(()=>teams.value[group.value])
const resources=['Agent · 经营分析助手','知识库 · 产品与销售资料','MCP · 企业文档检索','Skill · 项目复盘规范']
function save(){
 if(page.value===1)team.value.budget=team.value.limits[2]
 note.value=team.value.name+(page.value?'演示额度已保存':'演示配置已应用')+'，仅本页有效'
}
const period=ref(7), token=ref(false), users=ref(false), cost=ref(false)
const factor=computed(()=>(group.value?1.6:1)*(period.value===7?1:4.2))
const series=computed(()=>[82,116,94,145,132,171,188].map(v=>Math.round(v*factor.value)))
const format=(n:number)=>token.value?(n*360).toLocaleString():'¥'+n.toLocaleString()
const ranking=computed(()=>['产品团队','销售团队','运营团队','人力团队'].map((name,i)=>({name:users.value?['林晨','陈宇','李敏','刘佳'][i]:name,requests:[6720,4200,3100,1600][i]/(users.value?10:1),price:Math.round([1485,928,1015,420][i]/(users.value?10:1))})).sort((a,b)=>cost.value?b.price-a.price:b.requests-a.requests))
const workers=[
 ['经营分析助理','每天整理经营变化，提供可复核的分析摘要。','今日成交 38 笔，较昨日增加 6 笔。建议复核新增渠道的转化率。'],
 ['产品资料助理','依据产品知识库，回答团队常见问题。','已从产品手册整理操作步骤。打开分组权限，选择团队，勾选资源后应用配置。'],
 ['项目进展助理','汇总项目资料，整理每周进展与待办。','本周完成 6 项任务，剩余 2 项待产品团队验收。']
]
const trial=ref(-1)
</script>
<template>
<div class="demo" :class="{catalog:isModels,inline}">
 <aside v-if="!isModels">
  <span v-if="inline" class="brand">Star AI</span><RouterLink v-else class="brand" to="/">Star AI <small>Enterprise <b>Express</b></small></RouterLink>
  <nav><button v-for="(tab,i) in tabs" :key="tab" :aria-pressed="page===i" @click="page=i;note=''">{{tab}}</button></nav>
  <small>交互演示<br>使用虚构数据</small>
 </aside>
 <component :is="inline?'div':'main'" class="console-body" :role="inline?'region':'main'" aria-label="演示控制台">
  <header><strong :role="isModels || page===2 ? 'heading' : undefined" :aria-level="isModels || page===2 ? 1 : undefined">{{isModels?'模型管理':tabs[page]}}</strong><small>{{isModels?'Express':'演示环境'}}</small><RouterLink v-if="!inline" to="/"><ArrowLeft :size="15"/> {{isModels?'Star AI · ':''}}返回首页</RouterLink></header>
  <article v-if="isModels">
   <div class="row"><label class="search"><Search :size="16"/><input v-model="query" aria-label="搜索模型名称" placeholder="搜索模型名称…" type="search"></label><small>DeepSeek · 示例目录</small></div>
   <div v-if="selected.length" class="row">已选 {{selected.length}} 项<button @click="bulk(true)">启用所选</button><button @click="bulk(false)">停用所选</button></div>
   <section v-for="m in filtered" :key="m.name" class="model">
    <input type="checkbox" v-model="m.checked" :aria-label="'选择 '+m.name"><Bot :size="19"/>
    <div><strong>{{m.name}}</strong><small>输入 {{m.price}}</small><code>{{m.name}}</code></div>
    <button :class="{stop:m.enabled}" @click="m.enabled=!m.enabled"><CircleMinus v-if="m.enabled" :size="15"/><Check v-else :size="15"/>{{m.enabled?'停用':'启用'}}</button>
   </section>
   <p v-if="!filtered.length">没有匹配的模型。<button @click="query=''">清空搜索</button></p>
   <small>模型价格以实际供应为准 · 示例数据，仅本页有效</small>
  </article>
  <article v-else>
   <h1 v-if="page!==2">{{['让合适的人，使用合适的资源。','预算先设好，团队放心用。','','看清采用情况，让经验被看见。','你的 AI 团队'][page]}}</h1>
   <p v-if="page!==2">{{['按团队分配企业能力，员工登录即可使用。','为每个团队的特定模型，分别设置周期额度与总额度。','','了解团队的 AI 使用热度，发现值得推广的工作方式。','为团队安排各司其职的 AI 员工。'][page]}}</p>
   <div v-if="page<3" class="row">
    <label>分组 <select v-model="group" @change="note=''"><option v-for="(t,i) in teams" :key="i" :value="i">{{t.name}}</option></select></label>
    <template v-if="page===2"><label>周期 <select v-model="period"><option :value="7">近 7 天</option><option :value="30">近 30 天</option></select></label><button @click="token=!token">查看 {{token?'费用':'Token'}}</button></template>
   </div>
   <form v-if="page<2" @submit.prevent="save" @input="note=''">
    <template v-if="!page">
     <section><h2>资源可见范围</h2><div class="grid"><label v-for="(item,i) in resources" :key="item"><input type="checkbox" v-model="team.access" :value="i">{{item}}</label></div></section>
     <section><h2><label for="domains">客户端域名访问白名单</label></h2><input id="domains" v-model="team.domains"><p>按企业域名设置访问范围。</p></section>
    </template>
    <template v-else>
     <section><h2>当前额度适用范围</h2>{{team.name}} × deepseek/deepseek-flash</section>
     <section><h2>金额限额配置</h2><div class="grid"><label v-for="(label,i) in ['每日','每周','每月','总']" :key="label">{{label}}额度（元）<input type="number" required min="0" step="0.01" v-model.number="team.limits[i]"></label></div><p>按实际金额看预算，无需积分换算。</p></section>
    </template>
    <button class="primary">{{page?'保存演示额度':'应用演示配置'}}</button> <span role="status">{{note}}</span>
    <section v-if="page"><h2>本月使用情况 · 示例</h2>¥{{team.spent.toLocaleString()}} / ¥{{team.budget.toLocaleString()}}<progress :value="team.spent" :max="team.budget||1"/></section>
   </form>
   <template v-else-if="page===2">
    <section class="row"><strong>统计{{token?' Token':'费用'}}　{{format(series.reduce((a,b)=>a+b,0))}}</strong><strong>请求数　{{Math.round(4200*factor).toLocaleString()}}</strong><strong>活跃用户　{{group?36:24}}</strong></section>
    <section><h2>模型{{token?' Token':'费用'}}趋势</h2><div class="bars"><div v-for="(v,i) in series" :key="i">{{format(v)}}<i :style="{height:v/Math.max(...series)*135+'px'}"/>{{period===7?'11/'+(11+i):'第'+(i+1)+'段'}}</div></div></section>
    <section><h2>模型分布 · 示例</h2><table><thead><tr><th>模型</th><th>请求占比</th><th>费用占比</th></tr></thead><tbody><tr><td>DeepSeek</td><td>64%</td><td>52%</td></tr><tr><td>Qwen</td><td>36%</td><td>48%</td></tr></tbody></table></section>
   </template>
   <template v-else-if="page===3">
    <div class="row"><label>排名维度 <select v-model="users"><option :value="false">按分组</option><option :value="true">按用户</option></select></label><label>排序 <select v-model="cost"><option :value="false">请求数</option><option :value="true">费用</option></select></label></div>
    <section><table><thead><tr><th>排名</th><th>名称</th><th>请求数</th><th>费用</th></tr></thead><tbody><tr v-for="(r,i) in ranking" :key="r.name"><td>0{{i+1}}</td><td>{{r.name}}</td><td>{{r.requests.toLocaleString()}}</td><td>¥{{r.price.toLocaleString()}}</td></tr></tbody></table></section>
    <small>示例数据 · 按使用情况发现团队实践。</small>
   </template>
   <template v-else>
    <small>云端运行　组织上下文驱动　按授权执行</small>
    <section v-for="(w,i) in workers" :key="i"><h2><Sparkles :size="17"/> {{w[0]}}</h2><p>{{w[1]}}</p><div class="row">可使用<button @click="trial=trial===i?-1:i">{{trial===i?'收起结果':'试运行'}}</button></div><p v-if="trial===i" role="status">示例结果 · {{w[2]}}</p></section>
   </template>
  </article>
 </component>
</div>
</template>
<style scoped>
.demo{--accent:#245bff;--line:1px solid #e4e6eb;display:flex;background:#fff;color:#17181b;min-height:100dvh;font:14px/1.55 system-ui,sans-serif;color-scheme:light;accent-color:var(--accent)}
.demo *{box-sizing:border-box}
aside{width:184px;background:#fafafa;border-right:var(--line);padding:18px 12px}
a,button,.row,.model,header,.search,.grid label{display:flex;align-items:center;gap:9px}
a{color:inherit;text-decoration:none}
.brand{display:block;font-size:19px;font-weight:700;padding:0 8px 26px}
small,code{display:block;color:#505766;font-size:12px;font-weight:400}
b,span,header a:hover{color:var(--accent)}
button,select,input{font:inherit;background:white;color:inherit;border:var(--line);border-radius:7px;padding:7px 11px;cursor:pointer}
input:not([type=checkbox]){width:100%;cursor:text;min-width:0}
input[type=checkbox]{width:16px;height:16px;flex:none}
button:hover,nav button[aria-pressed=true]{background:#edf2ff;color:var(--accent)}
nav button{background:transparent;border:none;width:100%;margin-bottom:5px;padding:10px 12px}
aside>small{margin:30px 10px}
.console-body{flex:1;min-width:0}
header{height:65px;border-bottom:var(--line);padding:0 24px}
header strong,header h1{margin:0;line-height:1.4;font-size:20px}
header small{background:#eff6ff;color:var(--accent);padding:3px 8px;border-radius:8px}
header a{margin-left:auto;font-size:13px}
article{padding:24px}
h1{font:bold clamp(21px,3vw,26px)/1.4 system-ui;margin:0}
p{color:#646a73;margin:7px 0 19px;font-size:13px}
.row{flex-wrap:wrap;gap:16px}
section{border:var(--line);padding:20px;border-radius:12px;margin:18px 0}
h2{font-size:16px;margin:0 0 12px}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.grid label{border:var(--line);border-radius:8px;padding:12px;white-space:nowrap;cursor:pointer}
.primary{display:inline-flex;color:#fff;background:var(--accent);border:0}
.primary:hover{background:#153cc1}
progress{display:block;width:100%;margin-top:10px}
table{width:100%;border-collapse:collapse;text-align:left}
td,th{border-bottom:var(--line);padding:12px 2px}
.bars{display:flex;align-items:end;justify-content:space-around;font-size:12px;text-align:center;overflow:auto}
.bars i{display:block;width:55%;margin:6px auto;background:var(--accent);border-radius:5px 5px 0 0}
.catalog article{padding:4px 20px}
.catalog header{border:0}
.search{width:min(680px,100%);padding-left:10px;border:var(--line);border-radius:8px;color:#535b68}
.search input{border:none;color:#141414}
.catalog .row{margin-bottom:18px}
.model{padding:14px 12px;margin:10px 0;font-size:13px;gap:13px}
.model div{min-width:0;overflow-wrap:anywhere}
.model button{margin-left:auto;flex:none;color:var(--accent);border-color:#bed1ff}
.model .stop{color:#9e4400;border-color:#ffd5b0}
.model small{margin:3px 0}
@media(max-width:870px){
.demo{display:block}
aside{width:auto;padding:10px;border-bottom:var(--line)}
.brand{display:flex;padding:0 5px 8px}
aside>small{display:none}
nav{display:flex;overflow:auto}
nav button{flex:none;width:auto;padding:7px;margin:0}
.grid{grid-template-columns:1fr}
article,.catalog article,section{padding:12px}
header{padding:0 12px;height:55px}
header strong,header h1{margin:0;line-height:1.4;font-size:17px}
header a{font-size:12px;gap:4px}
.model{gap:6px;padding:12px 5px}
.model>svg{display:none}
.model button{padding:6px}
.bars{justify-content:start;gap:8px}
.bars div{flex:1}
}
.demo.inline{min-height:100%;text-align:left}.inline .brand{pointer-events:none}
</style>
