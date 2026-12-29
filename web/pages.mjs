import {readFileSync,writeFileSync,mkdirSync} from 'node:fs'
import {dirname} from 'node:path'
const html=readFileSync('dist/index.html','utf8')
const pages={'ai-employee/index.html':'AI 员工','download/index.html':'下载中心'}
for(const [i,n] of ['client','models','admin'].entries())pages['enterprise-content/'+n+'-demo.html']=['员工工作台','模型管理','组织管理'][i]
for(const [,slug,title] of readFileSync('src/Docs.vue','utf8').matchAll(/^  \['([^']*)',\s*'([^']+)'/gm))pages['docs/zh/'+(slug?slug+'/':'')+'index.html']=title
for(const [f,t] of Object.entries(pages)){mkdirSync(dirname('dist/'+f),{recursive:true});writeFileSync('dist/'+f,html.replace(/<title>.*?<\/title>/,'<title>'+t+' · Star AI</title>'))}
