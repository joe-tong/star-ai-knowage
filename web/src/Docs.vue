<script setup lang="ts">
import { computed, nextTick, onMounted, onUnmounted, ref } from 'vue'
import { Search, ChevronRight, ChevronLeft, Menu, X, ArrowUpRight, BookOpen } from 'lucide-vue-next'

import {useRouter} from 'vue-router'
const router=useRouter()
const root = '/docs/zh/'
const url = (slug:string) => root + (slug ? slug + '/' : '') + (slug.startsWith('setup') ? '?docs=selfhost' : '')
type Topic = [string,string,string,string,string,string,string, string?]
const topics:Topic[] = [
  ['', '产品介绍','Star AI 将模型、知识库和工作工具放进同一个工作空间。团队成员可以在客户端完成任务，管理员可以统一管理访问范围和用量。','员工工作台','从一个具体问题开始。比如，准备一份销售复盘时，可以先让工作 Agent 整理渠道数据，再用多模型对话检查结论。引用内部资料时，回到知识库核对原文。','组织管理','管理员可以按部门分组，为不同团队分配模型和知识库。团队开始使用后，可在用量统计中查看资源消耗。','client'],
  ['quickstart','开通与上手','先确认自己是创建组织的管理员，还是已经收到邀请的成员。','创建或选择组织','管理员创建组织后，可以在试用期间邀请同事一起体验。已收到邀请的成员通过邀请链接加入对应组织，无需重复购买套餐。','邀请成员并登录','在用户管理中选择「邀请成员」，指定分组，设置链接有效期和使用次数。成员加入后，使用同一账号登录客户端。若看不到模型，请管理员检查分组权限和模型配置。','admin'],
  ['admin','管理后台概览','管理员通过组织管理平台维护成员、资源和用量。','配置工作空间','先按业务范围建立分组，再决定每组可以使用哪些模型、知识库和助手。邀请少量成员试用，确认他们能访问工作所需的资源。','检查使用情况','在用量统计中查看模型调用情况。遇到异常时，结合时间范围、成员和模型检查调用记录。','admin'],
  ['admin/user-management','用户管理','在组织中查看和维护成员，管理邀请、分组和配额。','成员邀请','先确认目标分组。为本次邀请设置合适的使用次数和有效期，再通过团队内部渠道发送链接。','编辑与维护','成员调岗时，核对新旧分组的资源范围，并检查个人配额是否仍适用。','admin'],
  ['admin/group-management','分组管理','用分组控制不同团队可以访问的资源。','创建分组','按部门或项目划分成员。例如销售与售后可以共用产品资料，同时分别维护客户跟进记录与故障处理流程。','资源权限','分别检查每个分组可以使用的模型、知识库和工具。邀请成员后，请成员核对客户端中的资源列表。','admin'],
  ['admin/service-provider','模型与服务商','管理组织可用的模型来源和服务商。','选择模型来源','聚合模型按组织可用的模型清单选择。需要自行接入时，先确认当前套餐支持的接入方式和服务商协议。','核对费用','比较输入与输出单价，结合任务的平均上下文长度估算费用。自行接入的模型按服务商规则结算。','models'],
  ['admin/model-settings','默认模型设置','为常用任务选择合适的默认模型。','助手与对话','用团队的典型问题比较回答准确性、延迟和使用成本。选择默认助手模型后，确认使用该助手的成员拥有对应权限。','话题命名与翻译','使用简短对话测试话题名称是否清晰。翻译任务建议选用包含业务术语的样例，逐项核对专有名词和数字。','models'],
  ['admin/assistant-management','助手管理','为重复性工作设置可复用的助手。','创建助手','说明助手负责的任务、输入内容和输出格式。例如会议纪要助手可按决定、负责人和截止日期整理记录。','验证与发布','使用不含敏感信息的示例检查输出，并测试缺少日期或负责人时的处理方式。确认结果后再向团队开放。','admin'],
  ['admin/agent-management','智能体管理','用智能体将多步任务组合为可检查的工作流程。','设计任务','先写明交付物和验收标准，再整理必要的材料与工具。例如销售复盘需要渠道数据、毛利口径以及复盘时间范围。','检查结果','核对合计数、计算口径和数据来源。将经过验证的步骤整理为团队可重复使用的操作说明。','client'],
  ['admin/knowledge-base','知识库管理','集中维护供团队查询的制度、产品资料和操作指南。','整理数据源','按业务主题组织文档，记录版本和生效时间。更新制度时及时清理失效内容，避免检索到互相冲突的答案。','维护与调优','准备一组团队经常提出的问题，用这些问题测试检索结果。若回答缺少依据，检查数据源内容和成员权限。','admin'],
  ['admin/usage-analytics','用量统计','了解不同团队和模型的调用分布。','筛选记录','选择要检查的时间范围，对照同一周期内的请求量和用量变化。','定位异常','发现某天用量突增时，进一步查看相关成员和模型的调用日志，核对该时段是否运行了集中任务。','admin'],
  ['client','客户端概览','在员工工作台使用多模型对话、知识库和工作 Agent。','从日常任务开始','整理一份会议纪要、翻译产品介绍，或根据已有资料起草常见问题清单。先说明任务背景，再约定输出格式。','体验工作台','交互演示使用内置样例数据。可以在演示中切换不同任务，了解各项工具的使用方式。','client'],
  ['client/download-and-login','下载与登录','在下载页选择与设备系统匹配的客户端。','加入组织','如果是团队新成员，请先通过有效邀请加入组织，再使用对应账号登录。','检查资源','检查当前组织和可用模型。如果缺少知识库或工具，联系管理员核对分组和权限。'],
  ['client/chat-and-agents','对话与智能体','根据工作目标选择对话或工作 Agent。','多模型对话','使用相同的问题和资料，对照不同模型的回答。注意核实引用、事实和数字，尤其是模型结论不一致的部分。','工作 Agent','需要分步骤处理资料时，说明任务范围、业务规则和完成标准。交付前核对各步骤的结果。','client'],
  ['client/knowledge-and-tools','知识库与工具','把组织已有的参考资料带入工作任务。','查询资料','尽量在问题中说明产品、版本与适用时间。例如询问某项售后政策时，补充产品型号和购买时间。','核对答案','回到原始制度或手册检查回答依据。若内容过期，向资料维护人反馈具体章节。','client'],
  ['pricing','定价方案','按使用人数、管理要求和部署环境选择方案。实际报价与权益以服务协议为准。','选择套餐','个人使用可以从单人工作台开始。团队统一使用前，建议先确定成员规模、模型来源和数据存放要求。','查看模型费用','聚合模型的费用随实际用量变化，输入与输出的单价可分别查看。自行接入的模型按对应服务商的计费规则结算。私有化部署需单独确认授权和服务范围。','models'],
  ['setup','安装与部署','私有化部署前，请与技术团队确认运行环境和授权范围。','选择部署方式','结合已有基础设施评估云应用、Docker 或 Helm 部署方式。列出数据库、网络和身份认证要求。','上线前检查','在测试环境中验证账号登录、访问范围和数据恢复流程。为后续升级保留配置记录和备份。'],
  ['contact','联系我们','准备一项具体的业务任务，便于沟通组织的使用需求。','方案咨询','说明团队人数、使用场景、模型接入需求和部署要求。需要私有化时，请补充已有的基础设施情况。','技术支持','准备客户端版本、操作系统、问题发生时间和复现步骤。分享截图前，请遮盖账号、密钥和业务数据。']
]
const plans = [['个人','独立使用对话与创作工具'],['团队','邀请成员，共享组织资源'],['企业','按部门管理资源权限与用量'],['私有化','在自有环境中部署与维护']]
const slug = location.pathname.replace(/^\/docs\/zh\/?/,'').replace(/\/+$/,'')
const index = topics.findIndex(t=>t[0]===slug)
const page = topics[index]
const query=ref(''), open=ref(false), input=ref<HTMLInputElement>()
const results=computed(()=>topics.filter(t=>t.join(' ').toLowerCase().includes(query.value.trim().toLowerCase())))
const groups=['快速开始','管理后台','客户端','方案与支持']
function group(path:string){return path.startsWith('admin')?1:path.startsWith('client')?2:['pricing','setup','contact'].includes(path)?3:0}
function firstResult(){
 const item=results.value[0]
 if(item && query.value.trim()) router.push(url(item[0]));open.value=false
}
function key(e:KeyboardEvent){
 if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k'){
  e.preventDefault();open.value=true;nextTick(()=>input.value?.focus())
 }
 if(e.key==='Escape'){open.value=false;query.value=''}
}
onMounted(()=>{document.title=(page?.[1]||'文档')+' · Star AI';window.addEventListener('keydown',key)})
onUnmounted(()=>window.removeEventListener('keydown',key))
</script>

<template>
<div class="docs">
 <button class="toggle" :aria-expanded="open" @click="open=!open"><component :is="open?X:Menu" :size="18"/>文档目录</button>
 <aside :class="{open}">
  <strong><BookOpen :size="19"/>Star AI 文档</strong>
  <label><Search :size="16"/><input ref="input" v-model="query" type="search" aria-label="搜索文档" placeholder="搜索文档" @keydown.enter="firstResult"><kbd v-if="!query">⌘ K</kbd></label>
  <nav aria-label="文档目录">
   <template v-for="(g,i) in groups" :key="g">
    <section v-if="results.some(t=>group(t[0])===i)">
     <b>{{g}}</b>
     <RouterLink v-for="t in results.filter(t=>group(t[0])===i)" :key="t[0]" :to="url(t[0])" :aria-current="slug===t[0]?'page':undefined">{{t[1]}}</RouterLink>
    </section>
   </template>
   <p v-if="!results.length">未找到匹配文档</p>
  </nav>
 </aside>
 <article role="main" v-if="page">
  <div class="crumb"><RouterLink :to="root">文档</RouterLink><ChevronRight :size="14"/>{{groups[group(slug)]}}</div>
  <h1>{{page[1]}}</h1><small>产品演示指南 · 账号与部署流程仅作说明，当前体验使用本地示例。</small><p class="docIntro">{{page[2]}}</p>
  <h2 id="start">{{page[3]}}</h2><p>{{page[4]}}</p>
  <dl v-if="slug==='pricing'"><div v-for="plan in plans" :key="plan[0]"><dt>{{plan[0]}}</dt><dd>{{plan[1]}}</dd></div></dl>
  <h2 id="more">{{page[5]}}</h2><p>{{page[6]}}</p>
  <div class="links">
   <RouterLink v-if="page[7]" :to="'/enterprise-content/'+page[7]+'-demo.html'">体验{{page[7]==='client'?'员工工作台':page[7]==='models'?'模型管理':'管理后台'}}<ArrowUpRight :size="16"/></RouterLink>
   <RouterLink v-if="slug==='pricing'||slug==='setup'||slug==='contact'" to="/?enterprise-modal=contact">咨询方案<ArrowUpRight :size="16"/></RouterLink>
   <RouterLink v-if="slug.startsWith('client')||slug==='quickstart'" to="/download">下载中心<ArrowUpRight :size="16"/></RouterLink>
  </div>
  <div class="pager">
   <RouterLink v-if="index>0" :to="url(topics[index-1][0])"><ChevronLeft :size="16"/>{{topics[index-1][1]}}</RouterLink>
   <RouterLink v-if="topics[index+1]" class="next" :to="url(topics[index+1][0])">{{topics[index+1][1]}}<ChevronRight :size="16"/></RouterLink>
  </div>
 </article>
 <article role="main" v-else><h1>未找到此文档</h1><RouterLink :to="root">返回文档首页</RouterLink></article>
 <div v-if="page" class="toc" role="navigation" aria-label="本页目录"><b>本页目录</b><RouterLink to="#start">{{page[3]}}</RouterLink><RouterLink to="#more">{{page[5]}}</RouterLink></div>
</div>
</template>

<style scoped>
.docs{max-width:1392px;margin:auto;display:grid;grid-template-columns:248px minmax(0,1fr) 174px;gap:clamp(30px,5vw,84px);padding:0 32px;color:#161f32;background:#fff;line-height:1.65;text-align:left}
.docs a{color:#245bff;text-decoration:none}
.docs a:hover{text-decoration:underline}
aside,.toc{position:sticky;top:68px;align-self:start;font-size:14px}
aside{height:calc(100dvh - 68px);overflow:auto;border-right:1px solid #e7eaf1;padding:28px 22px 36px 0;scrollbar-width:thin}
strong,label,.crumb,.links a,.pager a{display:flex;align-items:center;gap:9px}
strong{font-size:18px}
label{padding:9px 11px;margin:20px 0;background:#f6f8fb;color:#62718b;border-radius:9px;border:1px solid #e6eaf0}
.docs label:focus-within{outline:2px solid #245bff}
input{background:none;min-width:0;flex:1;border:0;outline:0;font:inherit;color:#202a40}
kbd{font:12px system-ui}
section{margin:20px 0;padding:0;min-height:0}
section b{display:block;margin:0 10px 6px}
.docs nav a,.docs .toc a{display:block;color:#515e75;padding:6px 10px;border-radius:7px}
.docs nav a:hover,.docs nav a[aria-current]{background:#edf3ff;color:#245bff;text-decoration:none}
article{padding:48px 0 80px;min-width:0}
.crumb,.crumb a{font-size:14px;color:#64748b}
h1,h2{font-weight:700;letter-spacing:-.02em;line-height:1.35}
h1{font-size:36px;margin:22px 0 14px}
h2{font-size:23px;margin:35px 0 12px;scroll-margin-top:130px}
p{font-size:16px;line-height:1.95;color:#39465c;margin:0 0 18px}
.docIntro{font-size:17px;padding-bottom:26px;border-bottom:1px solid #e8ebf1}
.toc{top:122px;border-left:1px solid #e7eaf1;padding-left:17px}
.docs .toc a{padding:6px 0;font-size:13px}
.links,.pager{display:flex;gap:16px;flex-wrap:wrap;font-size:14px}
.links{margin:28px 0}
.pager{margin-top:48px;border-top:1px solid #e7eaf1;padding-top:24px}
.pager a{border:1px solid #e0e6ef;border-radius:10px;padding:15px;flex:1}
.next{justify-content:flex-end;text-align:right}
dl{border:1px solid #e0e6ef;border-radius:12px;overflow:hidden}
dl div{display:flex;gap:12px;padding:13px 18px;font-size:15px}
dl div+div{border-top:1px solid #e0e6ef}
dt{min-width:66px;font-weight:600}
dd{margin:0;color:#46546b}
.toggle{display:none}
@media(max-width:1100px){.docs{grid-template-columns:215px minmax(0,1fr)}.toc{display:none}}
@media(max-width:800px){.docs{display:block;padding:0 20px}.toggle{display:flex;align-items:center;gap:8px;padding:15px 0;background:white;color:#293650;border:0;border-bottom:1px solid #e7eaf1;width:100%;font:inherit}aside{display:none;position:static;height:auto;max-height:60dvh;border-right:none;padding:16px 0}aside.open{display:block}article{padding:25px 0 60px}h1{font-size:29px}h2{font-size:21px}.pager{gap:8px}.pager a{padding:10px;gap:4px}.pager svg{flex-shrink:0}}
</style>
