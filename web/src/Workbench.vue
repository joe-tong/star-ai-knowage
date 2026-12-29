<script setup lang="ts">
import { ref,computed,nextTick,watch,onBeforeUnmount } from 'vue'
import { Sparkles, BookOpen, Layers, Languages, Palette, Code2, Clock, PanelLeft, Plus, ArrowUp, FileText, Trash2, ChevronRight, Check, X, Home, Square, RotateCcw } from 'lucide-vue-next'
const props=withDefaults(defineProps<{scenario?:number,inline?:boolean}>(),{scenario:0})
const cases=[
 {label:'工作助手',icon:Sparkles,title:'10 月销售经营复盘',q:'三个渠道中，哪些在增长？哪些值得继续投入？',doc:'渠道销售数据.csv',source:'渠道　　　 9 月 → 10 月（万元）\n直营　　　 40 → 50\n电商　　　 30 → 33\n分销　　　 20 → 18',answer:'10 月销售额 101 万元，较 9 月的 90 万元增长 12.2%。\n\n直营增长 25%，贡献了 10 万元增量。建议优先验证直营扩量后的获客成本。电商增长 10%，可小规模测试新活动。分销下降 10%，先复查库存和退货率。'},
 {label:'知识库',icon:BookOpen,title:'查询员工差旅制度',q:'出差回来后几天内需要报销？要准备什么材料？',doc:'员工差旅制度.pdf · 第 4 条',source:'员工须在出差结束后 10 个工作日内发起报销，附出差审批单、行程单和合规发票。',answer:'请在出差结束后 10 个工作日内提交报销申请。\n\n需要准备三份材料\n1. 出差审批单\n2. 行程单\n3. 合规发票'},
 {label:'多模型',icon:Layers,title:'比较两种写作方案',q:'为团队知识库写一句发布文案。',doc:'产品简报.md',source:'目标用户为跨部门团队。重点介绍答案溯源和经验复用。',answer:'模型 A · 简明版\n让每个答案都有出处，让每次积累都能复用。\n\n模型 B · 场景版\n新人第一次提问，也能找到前辈验证过的方法。'},
 {label:'翻译',icon:Languages,title:'商务邮件翻译',q:'请把这封会议邀请翻译成英文。',doc:'会议邀请.txt',source:'大家好，请在周五之前确认是否可以参加下周一的项目复盘会。谢谢！',answer:'Hello team,\n\nPlease confirm by Friday whether you can attend next Monday’s project retrospective.\n\nThank you!'},
 {label:'绘图',icon:Palette,title:'品牌海报设计',q:'设计一张蓝色渐变的山峰主题海报。',doc:'品牌设计指南.md',source:'使用蓝色主调、抽象山峰与日出，主题为「向新高度」。',answer:'向新高度 · 矢量海报预览'},
 {label:'代码',icon:Code2,title:'编写数据分析函数',q:'用 JavaScript 计算销售额环比增长率。',doc:'指标定义.md',source:'环比增长率 = (本期值 − 上期值) ÷ 上期值。上期为零时返回 null。',answer:'function growth(current, previous) {\n  if (previous === 0) return null\n  return (current - previous) / previous\n}\n\ngrowth(50, 40) // 0.25'},
 {label:'定时任务',icon:Clock,title:'安排每周简报',q:'每周一早上 9 点汇总上周销售情况。',doc:'周报模板.md',source:'每周汇总销售额、渠道增长和待跟进事项。',answer:'任务预览 · 每周销售简报\n\n时间　每周一 09:00（北京时间）\n内容　上周销售额、渠道变化和跟进清单\n\n仅展示计划，未创建后台任务。'}
]
type Turn={question:string;answer:string;response:string;state:"running"|"stopped"|"done"}
type Chat={id:number;mode:number;turns:Turn[]}
const history=ref<Chat[]>([])
const valid=(n:number)=>cases[n]?n:0
const mode=ref(valid(props.scenario)),current=computed(()=>cases[mode.value]!)
const open=ref(!matchMedia('(max-width: 760px)').matches),draft=ref(''),scroll=ref<HTMLElement>(),source=ref<HTMLDialogElement>()
const active=ref<Chat>({id:0,mode:mode.value,turns:[]})
const running=ref<Turn>()
const busy=computed(()=>!!running.value)
let timer:number|undefined
function stop(){
 window.clearTimeout(timer)
 if(running.value)running.value.state='stopped'
 running.value=undefined
}
onBeforeUnmount(stop)
function generate(turn:Turn){
 if(busy.value)return
 turn.state='running'
 turn.answer=''
 running.value=turn
 bottom()
 const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches
 const chunk=Math.max(2,Math.ceil(turn.response.length/19))
 function step(){
  const pane=scroll.value
  const follow=pane&&pane.scrollHeight-pane.clientHeight-pane.scrollTop<48
  turn.answer=reduced?turn.response:turn.response.slice(0,turn.answer.length+chunk)
  if(turn.answer===turn.response){
   turn.state='done'
   running.value=undefined
  }else timer=window.setTimeout(step,65)
  if(follow)bottom()
 }
 timer=window.setTimeout(step,200)
}
let serial=0
function select(n:number,chat?:Chat){
 stop()
 mode.value=valid(n)
 active.value=chat??{id:0,mode:mode.value,turns:[]}
 draft.value=''
 if(matchMedia('(max-width: 760px)').matches) open.value=false
 nextTick(()=>scroll.value?.scrollTo(0,chat?scroll.value.scrollHeight:0))
}
watch(()=>props.scenario,n=>select(n))
function bottom(){nextTick(()=>scroll.value?.scrollTo(0,scroll.value.scrollHeight))}
function send(sample=false){
 const c=current.value,q=sample?c.q:draft.value.trim()
 if(!q||busy.value)return
 const chat=active.value
 if(!chat.id){chat.id=++serial;history.value.unshift(chat)}
 const ok=sample||q===c.q||/总结|分析|示例|继续|运行/.test(q)||q.split('').some((_,i)=>i>0&&(c.q+c.source+c.title).includes(q.slice(i-1,i+1)))
 const response=/来源|原文|引用/.test(q)?c.source:ok?c.answer:'当前为本地演示，仅能使用「'+c.doc+'」中的示例资料。请点击“运行示例”查看预设结果，或输入“查看原文”。'
 chat.turns.push({question:q,answer:'',response,state:'running'})
 draft.value=''
 generate(chat.turns[chat.turns.length-1]!)
}
function remove(chat:Chat){
 history.value=history.value.filter(x=>x.id!==chat.id)
 if(active.value===chat)select(mode.value)
}
defineExpose({mode,select})
</script>
<template>
<div class="desk" :class="{inline}" @keydown.esc="open=false">
 <button v-if="open" class="veil" aria-label="关闭侧栏" @click="open=false"></button>
 <aside v-if="open">
  <div class="brand"><Sparkles :size="23"/>Star AI<button aria-label="关闭侧栏" @click="open=false"><X :size="17"/></button></div>
  <button class="new" @click="select(mode)"><Plus :size="17"/>新建对话</button>
  <small>工作场景</small>
  <button v-for="(c,i) in cases" :key="i" :aria-pressed="i===mode" @click="select(i)"><component :is="c.icon" :size="17"/>{{c.label}}</button>
  <small>本次会话历史</small>
  <div class="past">
   <div v-for="h in history" :key="h.id"><button :aria-pressed="h.id===active.id" @click="select(h.mode,h)"><span>{{h.turns[0]?.question}}</span></button><button aria-label="删除对话" @click="remove(h)"><Trash2 :size="14"/></button></div>
   <p v-if="!history.length">暂无对话</p>
  </div>
  <RouterLink v-if="!inline" to="/"><Home :size="16"/>返回首页</RouterLink>
 </aside>
 <section :role="inline?'region':'main'" aria-label="员工工作台">
  <div class="bar"><button aria-label="切换侧栏" :aria-expanded="open" @click="open=!open"><PanelLeft :size="18"/></button>员工工作台<ChevronRight :size="14"/><b>{{current.label}}</b><RouterLink v-if="!inline" to="/">首页</RouterLink></div>
  <div class="stream" ref="scroll">
   <div class="wrap">
    <div class="by"><span><component :is="current.icon" :size="19"/></span>Star AI · {{current.label}}<em>本地演示</em></div>
    <h1>{{current.title}}</h1>
    <div class="brief" :key="mode">
     <small>示例任务与资料</small><p>{{current.q}}</p>
     <button class="file" @click="source?.showModal()"><FileText :size="15"/>{{current.doc}}</button>
    </div>
    <div v-if="!active.turns.length" class="intro"><b><Check :size="17"/>准备就绪</b><p>点击「运行示例」查看模拟结果，或输入与示例资料相关的问题。</p></div>
    <article v-for="(t,i) in active.turns" :key="active.id+'-'+i">
     <p class="ask">{{t.question}}</p>
     <div class="by"><Sparkles :size="17" color="#245bff"/>Star AI</div>
     <div aria-live="polite" :aria-busy="t.state==='running'" class="reply" :class="{typing:t.state==='running',code:mode===5&&t.answer===current.answer}">{{t.answer||(t.state==='stopped'?'': '正在整理示例资料…')}}</div>
     <div v-if="mode===4&&t.answer===current.answer" class="poster">向新高度</div>
     <div class="actions">
     <small v-if="t.state==='stopped'" role="status">已停止生成</small>
     <button v-if="t.state==='done'" class="file"  @click="source?.showModal()"><BookOpen :size="15"/>引用 · {{current.doc}}</button>
     <button v-if="t.state!=='running'" class="retry" :disabled="busy" @click="generate(t)"><RotateCcw :size="14"/>重试</button>
     </div>
    </article>
   </div>
  </div>
  <div class="wrap end">
   <div class="compose">
    <textarea v-model="draft" rows="2" maxlength="1500" placeholder="输入问题，或点击「运行示例」" aria-label="输入问题" @keydown.enter.exact="e=>{if(!e.isComposing){e.preventDefault();send()}}"></textarea>
    <div class="tools"><button @click="source?.showModal()"><BookOpen :size="16"/>示例资料</button><button v-if="busy" class="run stop" @click="stop"><Square :size="12" fill="currentColor"/>停止生成</button><button v-else class="run" @click="send(true)">运行示例</button><button class="go" :disabled="busy||!draft.trim()" aria-label="发送" @click="send()"><ArrowUp :size="19"/></button></div>
   </div>
   <p>内置示例 · 未连接模型 · 刷新后清除对话</p>
  </div>
 </section>
 <dialog ref="source"><div class="by">{{current.doc}}<button aria-label="关闭资料" @click="source?.close()"><X :size="18"/></button></div><p class="reply">{{current.source}}</p></dialog>
</div>
</template>
<style scoped>
.desk,.desk *{box-sizing:border-box}
.desk{position:fixed;inset:0;display:flex;background:#fff;color:#1e2431;font:14px/1.6 system-ui,sans-serif;--blue:#245bff;text-align:left}
button,a,.brand,.bar,.by,.tools,.intro b,.past>div{display:flex;align-items:center;gap:9px}
button,a{cursor:pointer;background:none;border:0;text-decoration:none;color:inherit;font:inherit;padding:8px 10px;border-radius:8px;text-align:left}
button:hover,a:hover{background:#f0f2f6}
button:disabled{opacity:.45;cursor:default}
aside{display:flex;flex-direction:column;background:#f8f9fc;width:226px;padding:15px 12px;overflow:auto;border-right:1px solid #e8ebf1}
aside>*{flex-shrink:0}
.brand{font-size:20px;font-weight:700;color:var(--blue);padding-left:9px}
.brand button,.by button,.bar a,.run{margin-left:auto}
.new,button[aria-pressed=true]{background:#e8eeff;color:var(--blue);font-weight:600}
.new{margin-top:16px;justify-content:center;border:1px solid #d2dfff;background:white}
small,.intro p,.past p,.end p{color:#515f74;font-size:13px}
aside small{margin:22px 10px 6px}
.past{flex:auto;min-height:95px;overflow:auto;margin-bottom:12px}
.past p{padding-left:10px}
.past button:first-child{min-width:0;flex:1}
.past span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
section{display:flex;min-width:0;flex:1;flex-direction:column;padding:0}
.bar{padding:9px 18px;border-bottom:1px solid #edf0f5;color:#515f74}
.bar b{color:#1e2431}
.stream{overflow:auto;flex:1;padding:35px 0}
.wrap{width:min(920px,92%);margin:auto}
.by{font-weight:600}
.by span{display:grid;place-items:center;background:#edf2ff;color:var(--blue);border-radius:10px;width:35px;height:35px}
em{font:12px system-ui;color:#515f74}
h1{font-size:25px;font-weight:650;letter-spacing:0;line-height:1.4;margin:24px 0 20px;border-bottom:1px solid #e5e8ed;padding:0 0 12px}
.brief,dialog{border:1px solid #e4e7ec;background:#fafbfc;padding:22px 24px;border-radius:16px}
.brief p{margin:10px 0 18px;font-size:17px}
.file{font-size:13px;background:white;border:1px solid #e1e5ec;padding:6px 10px}
.intro{margin-top:24px}
.ask{margin:26px 0 18px auto;width:fit-content;max-width:88%;border-radius:16px 16px 3px 16px;background:#ebf1ff;padding:12px 16px;overflow-wrap:anywhere}
.reply{white-space:pre-wrap;line-height:1.9;margin:12px 0 18px;overflow-wrap:anywhere;font-size:15px}
.code{background:#f3f6fc;font:14px/1.8 monospace;padding:16px;border-radius:10px}
.poster{position:relative;isolation:isolate;overflow:hidden;background:radial-gradient(circle at 68% 51%,#ffedce 0 12%,transparent 12.3%),linear-gradient(#6491ff,#e3f3ff);aspect-ratio:2.2;max-width:500px;border-radius:14px;padding:22px;font-size:24px;color:white;margin-bottom:14px}
.poster:after{content:'';position:absolute;inset:0;background:linear-gradient(160deg,#649aff,#1832a8);clip-path:polygon(0 85%,35% 45%,58% 74%,80% 40%,100% 70%,100% 100%,0 100%);z-index:-1}
.compose{padding:14px;border:1px solid #dfe3eb;border-radius:19px;box-shadow:0 3px 14px #19315b0a}
.compose:focus-within{border-color:#91abff}
textarea{background:white;display:block;width:100%;border:0;resize:none;outline:none;color:#1e2431;font:inherit}
.tools{gap:5px;font-size:13px}
.run,.go{background:var(--blue);color:white}
.run:hover,.go:hover{background:#1847cc}
.go{border-radius:50%;padding:8px}
.end p{text-align:center;font-size:12px;margin:8px 0 12px}
dialog{margin:auto;width:min(450px,90%);color:#202735;background:white}
dialog::backdrop,.veil{background:#14213e55}
.veil{display:none}
@media(max-width:760px){
aside{position:absolute;inset:0 auto 0 0;z-index:3;width:min(270px,86%)}
.veil{display:block;position:absolute;inset:0;width:100%;height:100%;z-index:2;border-radius:0}
.veil:hover{background:#14213e55}
.bar{padding:7px;gap:4px;font-size:13px}
.stream{padding:20px 0}
h1{font-size:21px;margin:16px 0}
.brief{padding:14px}
.brief p{font-size:15px}
.compose{padding:9px}
}
.desk.inline{position:relative;height:100%;inset:auto;overflow:hidden}.inline .stream{padding:20px 0}
.actions{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.retry{font-size:13px;color:#43516a}
.typing::after{content:'';display:inline-block;background:var(--blue);width:3px;height:1em;vertical-align:-.12em;margin-left:3px}
@media(prefers-reduced-motion:no-preference){
 .desk button{transition:background-color .16s,color .16s,transform .16s}
 .desk button:active:not(:disabled){transform:scale(.97)}
 .brief,.ask,.poster,.actions:not(:empty),dialog[open]{animation:deskEnter .25s ease-out}
 .typing::after{animation:deskBlink .65s ease-in-out infinite alternate}
 .compose{transition:border-color .2s,box-shadow .2s}
 .compose:focus-within{box-shadow:0 4px 18px #245bff12}
}
@keyframes deskEnter{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:translateY(0)}}
@keyframes deskBlink{to{opacity:.22}}
</style>
