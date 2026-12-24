import re, base64, html
old = open("template.html", encoding="utf-8").read()
head = old[:old.index('<div class="wrap">')+len('<div class="wrap">')]
script = old[old.index('<div class="toast" id="toast"></div>'):]
body = open("body.html", encoding="utf-8").read()

# --- header: 5 days
head = head.replace('<div class="brand" id="prog-text">0 / 4 天</div>','<div class="brand" id="prog-text">0 / 5 天</div>')
head = head.replace('<button class="tab" role="tab" data-go="4">第 4 天</button>','<button class="tab" role="tab" data-go="4">第 4 天</button>\n    <button class="tab" role="tab" data-go="5">第 5 天</button>')
head = head.replace('<title>AI for Everyone · 第一章 · 每日学习版（改版样张）</title>','<title>AI for Everyone · 第一章 · 每日学习版（改版样张 v4）</title>')
css_add = """
.term{border:0;background:none;padding:0;font:inherit;color:inherit;border-bottom:1.5px dotted var(--accent);cursor:pointer;line-height:inherit}
.term-note{display:block;list-style:none;font-size:.85rem;color:var(--ink);background:var(--accent-soft);border-radius:.35rem;margin:.3rem 0 .5rem;padding:.35rem .6rem}
a.src{display:inline-block;background:none;border:0;padding:0 .1rem;margin-left:.35rem;font-size:.66rem;line-height:1.4;color:#8b948f;text-decoration:none;border-bottom:1px dotted #b9c2bd;vertical-align:.12em;white-space:nowrap}
a.src::after{content:" ↗";font-size:.6rem}
.recap{margin:1.4rem 0 .4rem;padding:.85rem 1rem;border:1.5px solid var(--accent);border-radius:.6rem;background:#fff;font-size:.98rem}
.recap b{display:block;color:var(--accent);font-size:.8rem;letter-spacing:.06em;margin-bottom:.2rem}
.lesson ol{padding-left:1.3rem;margin:.4rem 0}
.lesson ol li{margin:.35rem 0}
.extra p{margin:0}
caption{caption-side:bottom}
.tabs.more{-webkit-mask-image:linear-gradient(to right,#000 82%,transparent);mask-image:linear-gradient(to right,#000 82%,transparent)}
"""
head = head.replace("[hidden]{display:none!important}", css_add + "[hidden]{display:none!important}")
assert "0 / 5 天" in head and 'data-go="5"' in head and ".recap" in head

# --- script: 5 days + term chips
rep = [
 ('  // source chips\n  $$(".src").forEach(function(b){b.addEventListener("click",function(){\n    var n=b.nextElementSibling;\n    if(n&&n.classList&&n.classList.contains("src-note")){n.remove();return}\n    var s=document.createElement("span");s.className="src-note";s.textContent="原课："+b.dataset.src;b.insertAdjacentElement("afterend",s);\n  })});\n\n', '  // source links: show timestamp when filled in\n  $$("a.src").forEach(function(a){if(a.dataset.t){a.textContent="视频 · "+a.dataset.label+" · "+a.dataset.t;a.title="打开课程页后，把进度条拖到 "+a.dataset.t}});\n\n'),
 ('var KEY="afe-ch1-daily-v1";','var KEY="afe-ch1-daily-v2";'),
 ('var dayName={"1":"第 1 天","2":"第 2 天","3":"第 3 天","4":"第 4 天","test":"章末小测"};','var dayName={"1":"第 1 天","2":"第 2 天","3":"第 3 天","4":"第 4 天","5":"第 5 天","test":"章末小测"};'),
 ('if(/^[234]$/.test(id))renderReview(id);','if(/^[2345]$/.test(id))renderReview(id);'),
 ('function firstTodo(){for(var d=1;d<=4;d++)','function firstTodo(){for(var d=1;d<=5;d++)'),
 ('var n=0;for(var d=1;d<=4;d++)if(st.done[d])n++;','var n=0;for(var d=1;d<=5;d++)if(st.done[d])n++;'),
 ('$("#prog-text").textContent=n+" / 4 天";','$("#prog-text").textContent=n+" / 5 天";'),
 ('$("#prog-bar").style.width=(n/4*100)+"%";','$("#prog-bar").style.width=(n/5*100)+"%";'),
 ('(n<4?"继续："+dayName[firstTodo()]:"去做章末小测")','(n<5?"继续："+dayName[firstTodo()]:"去做章末小测")'),
 ('toast(d==="4"?"第一章正文学完了":"第 "+d+" 天完成，明天见");','toast(d==="5"?"第一章正文学完了":"第 "+d+" 天完成，明天见");'),
 ('  // finish\n','  // term chips\n  $$(".term").forEach(function(b){b.addEventListener("click",function(){\n    var host=b.closest("li,p")||b;var key=b.textContent;\n    var n=host.nextElementSibling;\n    while(n&&n.classList&&n.classList.contains("term-note")){if(n.dataset.term===key){n.remove();return}n=n.nextElementSibling}\n    var s=document.createElement(host.tagName==="LI"?"li":"div");s.className="term-note";s.dataset.term=key;s.textContent=key+"："+b.dataset.def;host.insertAdjacentElement("afterend",s);\n  })});\n\n  // finish\n'),
]
for a,b in rep:
    assert a in script, a
    script = script.replace(a,b)

def uri(p): return "data:image/svg+xml;base64," + base64.b64encode(open(p,"rb").read()).decode()
figs = {"FIG_A2B":"figs/ch1_img1.svg","FIG_TERMS":"figs/ch1_img2.svg","FIG_VISION":"figs/ch1_img6.svg",
        "FIG_WHYNOW":"why-now.svg","FIG_TSHIRT":"tshirt.svg","FIG_CANNOT":"can-cannot.svg"}
for k,p in figs.items():
    assert "{{%s}}"%k in body, k
    body = body.replace("{{%s}}"%k, uri(p))

def cjk(s): return len(re.findall(r"[一-鿿]", s))
def strip(s): return html.unescape(re.sub(r"<[^>]+>","",s))
core={}; deep=0; allday=0
for d in "12345":
    sec = re.search(r'<section class="pane day" data-pane="%s"[\s\S]*?</section>'%d, body).group(0)
    i = sec.index('<div class="step lesson">'); j = sec.index('<div class="step">', i)
    les = re.sub(r'<a class="src"[^>]*>[^<]*</a>|<button class="src"[^>]*>出处</button>','',sec[i:j])
    core[d] = cjk(strip(les))
    deep += sum(cjk(strip(x)) for x in re.findall(r'<details class="deep">([\s\S]*?)</details>', sec))
    allday += cjk(strip(sec))
print(core, sum(core.values()), deep, allday)
open("stats.txt","w").write(repr((core,sum(core.values()),deep,allday)))

internal = open("internal.html", encoding="utf-8").read().format(
    core=round(sum(core.values()),-2), allday=round(allday,-2), deep=round(deep,-2))
out = head + "\n" + body + '\n<details class="internal"><summary>改版说明（内部对比，不对外）</summary><div class="in">\n' + internal + '\n</div></details>\n\n</div>\n' + script
assert "{{" not in out
JS_TABS = '<script>\n(function(){var t=document.querySelector(".tabs");if(!t)return;\nfunction upd(){t.classList.toggle("more",t.scrollLeft+t.clientWidth<t.scrollWidth-4)}\nt.addEventListener("scroll",upd,{passive:true});window.addEventListener("resize",upd);\nt.addEventListener("click",function(e){var b=e.target.closest(".tab");if(b)b.scrollIntoView({inline:"nearest",block:"nearest"})});\nupd();})();\n</script>\n'
assert out.count("</body>")==1
out = out.replace("</body>", JS_TABS + "</body>")
open("ai-for-everyone-ch1-daily-v2.html","w",encoding="utf-8").write(out)
print("bytes", len(out))
