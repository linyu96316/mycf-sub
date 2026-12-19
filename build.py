import urllib.request, re
SUB="https://mycf96316.dpdns.org/848f5450-49c5-4ab8-8e79-30becc8c04a8/sub/clash"
text=urllib.request.urlopen(urllib.request.Request(SUB,headers={"User-Agent":"clash-verge"})).read().decode()
names=re.findall(r"- name: (.+)$",text,re.M)
pick=lambda k:[n for n in names if k in n][:20]
pool=pick("香港")+pick("台湾")+pick("日本")+pick("新加坡")
lst=lambda a:"\n".join("    - "+n for n in a)
header=open("header.yaml").read()
proxies=text[text.index("proxies:"):]
groups=f"""
proxy-groups:
- name: 🤖 Muse专用
  type: select
  proxies:
{lst(pool)}
- name: 📱 TG方便
  type: select
  proxies:
{lst(pool)}
- name: 🚀 节点选择
  type: select
  proxies: [♻️ 自动选择, 🤖 Muse专用, 📱 TG方便, DIRECT]
- name: ♻️ 自动选择
  type: url-test
  url: https://www.gstatic.com/generate_204
  interval: 600
  tolerance: 100
  lazy: true
  proxies:
{lst(names)}
rules:
- DOMAIN-SUFFIX,muse.ai,🤖 Muse专用
- DOMAIN-SUFFIX,meta.ai,🤖 Muse专用
- DOMAIN-SUFFIX,telegram.org,📱 TG方便
- DOMAIN-SUFFIX,t.me,📱 TG方便
- DOMAIN-SUFFIX,bilibili.com,DIRECT
- DOMAIN-SUFFIX,bilivideo.com,DIRECT
- DOMAIN-SUFFIX,hdslb.com,DIRECT
- DOMAIN-SUFFIX,baidu.com,DIRECT
- DOMAIN-SUFFIX,qq.com,DIRECT
- DOMAIN-SUFFIX,taobao.com,DIRECT
- DOMAIN-SUFFIX,jd.com,DIRECT
- DOMAIN-SUFFIX,cn,DIRECT
- GEOSITE,cn,DIRECT
- GEOIP,CN,DIRECT,no-resolve
- MATCH,🚀 节点选择
"""
open("clash.yaml","w").write(header+proxies+groups)
print(len(names),len(pool))
