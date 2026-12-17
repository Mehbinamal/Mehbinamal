import json,os,urllib.request
from html import escape
user=os.environ.get('GH_USER','Mehbinamal')
q='''query($u:String!){user(login:$u){followers{totalCount}
contributionsCollection{contributionCalendar{totalContributions}}
repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){totalCount
nodes{stargazerCount languages(first:10){edges{size node{name}}}}}}}'''
req=urllib.request.Request('https://api.github.com/graphql',json.dumps({'query':q,'variables':{'u':user}}).encode(),{'Authorization':'bearer '+os.environ['GITHUB_TOKEN']})
u=json.load(urllib.request.urlopen(req))['data']['user']
repos=u['repositories']
langs={}
for r in repos['nodes']:
    for e in r['languages']['edges']:
        n=e['node']['name']
        if n not in('Jupyter Notebook','HTML','CSS'): langs[n]=langs.get(n,0)+e['size']
total=sum(langs.values()) or 1
s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 270" width="900" font-family="Segoe UI,Helvetica,Arial,sans-serif" fill="#F6F4FA"><rect width="900" height="270" rx="18" fill="#1B1340"/>'
stats=[(u['contributionsCollection']['contributionCalendar']['totalContributions'],'contributions, past year'),(repos['totalCount'],'public repositories'),(sum(r['stargazerCount'] for r in repos['nodes']),'stars earned'),(u['followers']['totalCount'],'followers')]
for i,(v,label) in enumerate(stats):
    x=130+i*213
    s+=f'<text x="{x}" y="72" font-size="40" font-weight="700" text-anchor="middle">{v}</text><text x="{x}" y="100" font-size="14" fill="#B9B0D6" text-anchor="middle">{label}</text>'
for i,(n,v) in enumerate(sorted(langs.items(),key=lambda k:-k[1])[:5]):
    y=136+i*25; p=v/total
    s+=f'<text x="48" y="{y+9}" font-size="14">{escape(n)}</text><rect x="200" y="{y}" width="580" height="8" rx="4" fill="#2F2560"/><rect x="200" y="{y}" width="{580*p:.0f}" height="8" rx="4" fill="{["#9B4DCA","#E4586A","#F7B548"][i%3]}"><animate attributeName="width" from="0" to="{580*p:.0f}" dur="1.5s"/></rect><text x="852" y="{y+9}" font-size="14" text-anchor="end">{p:.0%}</text>'
open('assets/stats.svg','w').write(s+'</svg>')
