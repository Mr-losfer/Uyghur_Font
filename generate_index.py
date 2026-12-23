#!/usr/bin/env python3
"""Generate a fully static, responsive index.html for GitHub Pages from the font directory."""
import os, json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(BASE_DIR, 'font')

fonts = []
for root, dirs, files in os.walk(FONT_DIR):
    for f in files:
        if f.lower().endswith('.ttf'):
            full = os.path.join(root, f)
            rel = os.path.relpath(full, FONT_DIR).replace(os.sep, '/')
            cat = os.path.dirname(rel) or 'DEFAULT'
            fonts.append({'name': os.path.splitext(f)[0], 'cat': cat, 'path': rel})
fonts.sort(key=lambda x: (x['cat'].lower(), x['name'].lower()))

# category counts, keep DEFAULT (all) first then alphabetical
cats = {}
for f in fonts:
    cats[f['cat']] = cats.get(f['cat'], 0) + 1
cat_order = ['DEFAULT'] + sorted([c for c in cats if c != 'DEFAULT'])
categories = [{'name': c, 'count': cats[c]} for c in cat_order]

FONTS_JSON = json.dumps(fonts, ensure_ascii=False, separators=(',', ':'))
CATS_JSON = json.dumps(categories, ensure_ascii=False, separators=(',', ':'))

# ---------- SEO ----------
# Keywords: every individual font name + category names + generic terms.
keyword_items = [f['name'] for f in fonts]
keyword_items += [c['name'] for c in categories]
keyword_items += ['维吾尔语字体','维吾尔字体','维语字体','Uyghur font','Uyghur fonts',
                  'Uyghur typeface','维吾尔文字体','免费下载','字体库','字体下载','LOSFER']
# de-duplicate while preserving order
seen = set()
keyword_items = [x for x in keyword_items if not (x in seen or seen.add(x))]
SEO_KEYWORDS = ','.join(keyword_items)
SEO_DESCRIPTION = ('免费下载维吾尔语字体，包含 %d 款字体、%d 个分类（%s），如 Alkatip Basma、UKIJ、Alpsoft、UUSUN、IZBOL。'
                   '支持按分类浏览、搜索、在线预览与下载字体文件及 CSS 链接。' % (
                       len(fonts), len(categories), '、'.join(c['name'] for c in categories)))
# JSON-LD structured data: WebSite + ItemList of every font
ld_items = []
for i, f in enumerate(fonts, 1):
    ld_items.append({
        '@type': 'ListItem',
        'position': i,
        'name': f['name'],
        'url': 'https://Mr-losfer.github.io/Uyghur_Font/#font-' + str(i),
    })
jsonld = {
    '@context': 'https://schema.org',
    '@graph': [
        {'@type': 'WebSite', 'name': 'LOSFER / 维吾尔语字体库',
         'url': 'https://Mr-losfer.github.io/Uyghur_Font/',
         'description': SEO_DESCRIPTION,
         'inLanguage': ['zh-CN', 'ug'],
         'author': {'@type': 'Organization', 'name': 'LOSFER'}},
        {'@type': 'ItemList', 'name': '维吾尔语字体列表', 'numberOfItems': len(fonts),
         'itemListElement': ld_items},
    ],
}
SEO_JSONLD = '<script type="application/ld+json">\n' + json.dumps(jsonld, ensure_ascii=False, indent=2) + '\n</script>'

HTML = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="referrer" content="no-referrer">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>LOSFER / 维吾尔语字体库</title>
<meta name="description" content="__SEO_DESCRIPTION__">
<meta name="keywords" content="__SEO_KEYWORDS__">
<meta name="author" content="LOSFER">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="https://Mr-losfer.github.io/Uyghur_Font/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="LOSFER / 维吾尔语字体库">
<meta property="og:title" content="LOSFER / 维吾尔语字体库 - 免费下载维吾尔语字体">
<meta property="og:description" content="__SEO_DESCRIPTION__">
<meta property="og:url" content="https://Mr-losfer.github.io/Uyghur_Font/">
<meta property="og:locale" content="zh_CN">
<meta property="og:locale:alternate" content="ug">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="LOSFER / 维吾尔语字体库 - 免费下载维吾尔语字体">
<meta name="twitter:description" content="__SEO_DESCRIPTION__">
__SEO_JSONLD__
<style>
:root{--bg:#f7f8fa;--card:#fff;--text:#18181b;--muted:#71717a;--line:#e4e4e7;--primary:#18181b;--accent:#2563eb;--ok:#16a34a;--danger:#dc2626;--radius:16px}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--text);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"PingFang SC","Microsoft YaHei",sans-serif;font-size:14px;line-height:1.5}
.page{max-width:960px;margin:0 auto;padding:24px 16px calc(40px + env(safe-area-inset-bottom))}
.top{padding:8px 2px 22px}
.top-head{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}
.eyebrow{font-size:12px;color:var(--muted);letter-spacing:.08em;text-transform:uppercase}
.top h1{font-size:26px;line-height:1.2;margin:8px 0 6px;letter-spacing:-.02em}
.top p{margin:0;color:var(--muted);font-size:13px;max-width:560px}
.stats{display:flex;gap:8px;margin-top:14px;flex-wrap:wrap}
.stat{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--line);background:var(--card);border-radius:999px;padding:5px 12px;font-size:12px;color:var(--muted)}
.stat b{color:var(--text);font-size:13px;font-variant-numeric:tabular-nums}
.lang-btn,.back-btn{border:1px solid var(--line);background:var(--card);border-radius:999px;padding:7px 13px;color:var(--text);font:inherit;font-size:12px;white-space:nowrap;cursor:pointer;text-decoration:none;transition:.15s}
.lang-btn:active,.back-btn:active{transform:scale(.96)}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:18px;margin-bottom:14px;box-shadow:0 2px 10px rgba(0,0,0,.025)}
.card-title{font-size:15px;font-weight:700;margin-bottom:14px;display:flex;align-items:center;gap:8px}
.card-title .badge{font-size:11px;font-weight:500;color:var(--muted);background:#f4f4f5;border-radius:999px;padding:2px 8px}
.cat-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.cat-item{border:1px solid var(--line);border-radius:12px;padding:14px;cursor:pointer;background:var(--card);transition:all .15s;text-align:left;font:inherit;color:var(--text)}
.cat-item:hover{border-color:#a1a1aa}
.cat-item:active{transform:scale(.97)}
.cat-item.active{border-color:var(--primary);background:#fafafa;box-shadow:inset 0 0 0 1px var(--primary)}
.cat-name{font-size:15px;font-weight:700;word-break:break-word}
.cat-count{font-size:12px;color:var(--muted);margin-top:4px}
.hint{font-size:12px;color:var(--muted);line-height:1.6;margin-top:12px}
.back-row{display:flex;align-items:center;justify-content:space-between;margin-bottom:14px;gap:10px}
.search-row{display:flex;gap:8px;margin-bottom:14px}
.search-input{flex:1;height:40px;border:1px solid var(--line);border-radius:10px;padding:0 13px;font-size:13px;color:var(--text);background:#fafafa;font-family:inherit;min-width:0}
.search-input:focus{outline:none;border-color:var(--primary);background:#fff}
.toolbar{display:flex;align-items:center;gap:8px;margin-bottom:8px;flex-wrap:wrap}
.chip{border:1px solid var(--line);background:#fff;border-radius:999px;padding:5px 11px;font-size:12px;color:var(--muted);cursor:pointer;font-family:inherit}
.chip.active{background:var(--primary);color:#fff;border-color:var(--primary)}
.font-list{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
.url-item{border:1px solid var(--line);border-radius:12px;padding:12px;background:#fff;min-width:0}
.url-head{display:flex;align-items:center;gap:9px}
.url-index{flex:0 0 28px;height:28px;border-radius:8px;background:#f4f4f5;color:var(--muted);font-size:12px;display:flex;align-items:center;justify-content:center}
.font-info{flex:1;min-width:0}
.font-name{font-size:13px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.font-size{font-size:11px;color:var(--muted);margin-top:2px}
.action-bar{display:flex;gap:6px;margin-top:10px;flex-wrap:wrap}
.copy-btn{flex:0 0 auto;height:32px;padding:0 12px;border-radius:9px;border:1px solid var(--line);background:var(--card);color:var(--text);font-size:12px;cursor:pointer;font-family:inherit;text-decoration:none;display:inline-flex;align-items:center;justify-content:center;line-height:1;transition:.15s}
.copy-btn:active{transform:scale(.96)}
.copy-btn.dl{background:var(--primary);color:#fff;border-color:var(--primary)}
.copy-btn.css{color:var(--accent);border-color:var(--accent)}
.copy-btn.cp{color:var(--accent);border-color:var(--accent)}
.copy-btn.cp.ok{background:var(--ok);color:#fff;border-color:var(--ok)}
.preview-box{margin-top:10px;padding:12px 10px;background:#fafafa;border:1px dashed var(--line);border-radius:10px;text-align:center;word-break:break-word;min-height:76px;display:flex;flex-direction:column;justify-content:center;gap:2px;cursor:pointer}
.preview-box:hover{background:#f4f4f5}
.pv-line{font-size:14px;line-height:1.6}
.pv-line.pv-ug{font-size:22px;font-weight:600}
.pv-hint{font-size:11px;color:var(--muted);margin-top:4px}
.pv-loading{font-size:12px;color:var(--muted)}
.empty{text-align:center;color:var(--muted);font-size:13px;padding:36px 12px;grid-column:1/-1}
.disclaimer{font-size:11px;color:var(--danger);text-align:center;line-height:1.6;padding:6px 12px}
.toast{position:fixed;left:50%;bottom:28px;transform:translateX(-50%) translateY(20px);background:var(--primary);color:#fff;padding:10px 18px;border-radius:999px;font-size:13px;opacity:0;pointer-events:none;transition:.25s;z-index:9999;box-shadow:0 8px 24px rgba(0,0,0,.2)}
.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
.loading-screen{position:fixed;inset:0;background:var(--bg);display:flex;flex-direction:column;align-items:center;justify-content:center;z-index:9999;transition:opacity .35s ease}
.loading-screen.hide{opacity:0;pointer-events:none}
.spinner{width:44px;height:44px;border:3px solid var(--line);border-top-color:var(--text);border-radius:50%;animation:spin .8s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.loading-txt{margin-top:16px;font-size:14px;color:var(--muted)}
@media(max-width:720px){.page{padding:18px 12px calc(32px + env(safe-area-inset-bottom))}.cat-grid{grid-template-columns:repeat(2,1fr)}.font-list{grid-template-columns:1fr}.top h1{font-size:23px}.card{padding:15px}}
@media(max-width:380px){.cat-grid{grid-template-columns:1fr}.action-bar .copy-btn{flex:1 1 45%}}
</style>
</head>
<body>
<div id="pageLoading" class="loading-screen"><div class="spinner"></div><div class="loading-txt">يۈكلىنىۋاتىدۇ</div></div>

<div id="app" class="page">
  <header class="top">
    <div class="top-head">
      <div>
        <div class="eyebrow">LOSFER / UYGHUR FONTS</div>
        <h1 id="pageTitle">维吾尔语字体库</h1>
      </div>
      <button class="lang-btn" id="langBtn" type="button">ئۇيغۇرچە</button>
    </div>
    <p id="pageSub">免费下载维吾尔语字体，按分类浏览，点击预览按需加载，节省流量。支持字体文件与 CSS 链接复制。</p>
    <div class="stats">
      <span class="stat"><span id="statViewsLabel">总预览</span><b id="statViews">--</b></span>
      <span class="stat"><span id="statDownloadsLabel">总下载</span><b id="statDownloads">--</b></span>
    </div>
  </header>

  <section class="card" id="catCard">
    <div class="card-title" id="catTitle">字体分类</div>
    <div class="cat-grid" id="catGrid"></div>
    <div class="hint" id="catHint">选择分类查看字体；预览在滚动到可见区域时才加载字体文件，节省流量。</div>
  </section>

  <section class="card" id="fontCard" style="display:none">
    <div class="back-row">
      <button class="back-btn" id="backBtn" type="button">‹ 返回分类</button>
      <span id="fontTotal" class="cat-count"></span>
    </div>
    <div class="card-title"><span id="fontTitle">字体列表</span><span class="badge" id="catBadge"></span></div>
    <div class="search-row">
      <input class="search-input" id="searchInput" type="text" autocomplete="off">
    </div>
    <div class="toolbar">
      <button class="chip active" data-sort="name" type="button">名称</button>
      <button class="chip" data-sort="size" type="button">大小</button>
      <span class="hint" id="sortHint" style="margin:0"></span>
    </div>
    <div class="font-list" id="fontList"></div>
  </section>

  <div class="disclaimer" id="disclaimer">字体版权归原作者所有，仅限学习交流使用。</div>
</div>
<div class="toast" id="toast"></div>

<script>
(function(){
  var FONTS = __FONTS_JSON__;
  var CATS = __CATS_JSON__;
  var L = {
    zh:{
      title:'维吾尔语字体库',sub:'免费下载维吾尔语字体，按分类浏览，点击预览按需加载，节省流量。支持字体文件与 CSS 链接复制。',
      catTitle:'字体分类',catHint:'选择分类查看字体；预览在滚动到可见区域时才加载字体文件，节省流量。',
      fontTitle:'字体列表',back:'‹ 返回分类',search:'搜索字体名称或分类...',preview:'预览',hide:'收起',dl:'下载',css:'CSS',copy:'复制链接',copied:'已复制',
      empty:'没有找到匹配的字体',loading:'加载中...',total:function(n){return '共 '+n+' 个字体';},
      sample:'لوسفېر تورى\nLOSFER.CN\n欢迎来到 LOSFER\n1234567890',sampleHint:'维吾尔语 / 拉丁 / 中文 / 数字',
      sortName:'名称',sortSize:'大小',disclaimer:'字体版权归原作者所有，仅限学习交流使用。',toastCopied:'链接已复制到剪贴板'
      ,statViews:'总预览',statDownloads:'总下载'
    },
    ug:{
      title:'ئۇيغۇرچە خەت نۇسخىسى',sub:'ئۇيغۇرچە خەت نۇسخىلىرىنى ھەقسىز چۈشۈرۈڭ، تۈر بويىچە كۆرۈڭ، كۆرگەندە يۈكلىنىدۇ.',
      catTitle:'خەت تۈرلىرى',catHint:'تۈرنى تاللاپ كۆرۈڭ، كۆرۈش رايونىغا كەلگەندە خەت يۈكلىنىدۇ.',
      fontTitle:'خەت تىزىملىكى',back:'‹ قايتىش',search:'خەت ئىزدەش...',preview:'كۆرۈش',hide:'تاقاش',dl:'چۈشۈرۈش',css:'CSS',copy:'ئۇلانمىنى كۆچۈرۈش',copied:'كۆچۈرۈلدى',
      empty:'خەت تېپىلمىدى',loading:'يۈكلەنمەكتە...',total:function(n){return 'جەمئىي '+n+' خىل';},
      sample:'لوسفېر تورى\nLOSFER.CN\n欢迎来到 LOSFER\n1234567890',sampleHint:'ئۇيغۇرچە / لاتىن / خەنزۇچە / رەقەم',
      sortName:'ئىسىم',sortSize:'چوڭلۇقى',disclaimer:'خەت ھوقۇقى ئەسلى ئاپتورغا تەۋە، پەقەت ئۆگىنىش ئۈچۈن.',toastCopied:'ئۇلانما كۆچۈرۈلدى'
      ,statViews:'جەمئىي كۆرۈش',statDownloads:'جەمئىي چۈشۈرۈش'
    }
  };
  var lang = localStorage.getItem('ufont_lang') || 'zh';
  var t=L[lang], currentCat='', sortBy='name', observer=null;
  var loadedFonts={}, fontCache={};
  function $(id){return document.getElementById(id);}
  function esc(s){var d=document.createElement('div');d.textContent=s==null?'':String(s);return d.innerHTML;}
  function safeUrl(p){return p.split('/').map(encodeURIComponent).join('/');}
  function urlOf(f){return 'font/'+safeUrl(f.path);}
  function cssUrlOf(f){return 'css/'+safeUrl(f.path.replace(/\//g,'__')+'.css');}
  function catOf(f){return f.cat==='DEFAULT'?'DEFAULT':f.cat;}

  function applyLang(){
    t=L[lang];
    document.documentElement.lang=lang==='ug'?'ug':'zh-CN';
    document.documentElement.dir=lang==='ug'?'rtl':'ltr';
    document.body.dir=lang==='ug'?'rtl':'ltr';
    document.title=t.title+' / LOSFER';
    $('pageTitle').textContent=t.title; $('pageSub').textContent=t.sub;
    $('catTitle').textContent=t.catTitle; $('catHint').textContent=t.catHint;
    $('fontTitle').textContent=t.fontTitle; $('backBtn').textContent=t.back;
    $('searchInput').placeholder=t.search; $('disclaimer').textContent=t.disclaimer;
    $('langBtn').textContent=lang==='ug'?'中文':'ئۇيغۇرچە';
    $('statViewsLabel').textContent=t.statViews; $('statDownloadsLabel').textContent=t.statDownloads;
    document.querySelector('[data-sort="name"]').textContent=t.sortName;
    document.querySelector('[data-sort="size"]').textContent=t.sortSize;
    renderCats(); if(currentCat) renderFonts(currentCat);
  }
  $('langBtn').addEventListener('click',function(){lang=lang==='ug'?'zh':'ug';localStorage.setItem('ufont_lang',lang);applyLang();});

  function fontsOf(cat){if(cat==='DEFAULT')return FONTS;return FONTS.filter(function(f){return f.cat===cat;});}

  function renderCats(){
    var g=$('catGrid'),html='';
    CATS.forEach(function(c){
      var active=c.name===currentCat?' active':'';
      var disp=c.name==='DEFAULT'?(lang==='ug'?'ھەممىسى':'全部字体'):c.name;
      html+='<button class="cat-item'+active+'" data-cat="'+esc(c.name)+'">'+
              '<div class="cat-name">'+esc(disp)+'</div>'+
              '<div class="cat-count">'+c.count+' '+(lang==='ug'?'خىل':'个')+'</div></button>';
    });
    g.innerHTML=html;
    Array.prototype.forEach.call(g.querySelectorAll('.cat-item'),function(btn){
      btn.addEventListener('click',function(){showFonts(btn.getAttribute('data-cat'));});
    });
  }

  function showFonts(cat){
    currentCat=cat; $('catCard').style.display='none'; $('fontCard').style.display='block';
    $('catBadge').textContent=cat==='DEFAULT'?(lang==='ug'?'ھەممىسى':'全部'):cat;
    $('fontTotal').textContent=t.total(fontsOf(cat).length);
    renderCats(); renderFonts(cat);
    window.scrollTo({top:0,behavior:'smooth'});
  }

  function renderFonts(cat){
    var kw=($('searchInput').value||'').trim().toLowerCase();
    var list=fontsOf(cat).filter(function(f){
      return !kw||f.name.toLowerCase().indexOf(kw)!==-1||f.cat.toLowerCase().indexOf(kw)!==-1;
    });
    if(sortBy==='size')list.sort(function(a,b){return (b.path.length-a.path.length)||a.name.localeCompare(b.name);});
    else list.sort(function(a,b){return a.name.localeCompare(b.name);});
    $('fontTotal').textContent=t.total(list.length);
    var box=$('fontList');
    if(!list.length){box.innerHTML='<div class="empty">'+esc(t.empty)+'</div>';return;}
    var lines=t.sample.split('\n');
    box.innerHTML=list.map(function(f,i){
      var u=urlOf(f);
      return '<div class="url-item">'+
        '<div class="url-head"><span class="url-index">'+(i+1)+'</span>'+
          '<div class="font-info"><div class="font-name" title="'+esc(f.name)+'">'+esc(f.name)+'</div>'+
          '<div class="font-size">'+esc(f.cat)+' · '+esc((f.path.split('/').pop()||''))+'</div></div></div>'+
        '<div class="preview-box" data-url="'+esc(u)+'">'+
          '<div class="pv-line pv-ug">'+esc(lines[0]||'')+'</div>'+
          '<div class="pv-line">'+esc(lines[1]||'')+'</div>'+
          '<div class="pv-line">'+esc(lines[2]||'')+'</div>'+
          '<div class="pv-line">'+esc(lines[3]||'')+'</div>'+
          '<div class="pv-hint">'+esc(t.sampleHint)+'</div></div>'+
        '<div class="action-bar">'+
          '<a class="copy-btn dl" href="'+esc(u)+'" download>'+esc(t.dl)+'</a>'+
          '<button class="copy-btn css" data-css="'+esc(cssUrlOf(f))+'">'+esc(t.css)+'</button>'+
          '<button class="copy-btn cp" data-cp="'+esc(u)+'">'+esc(t.copy)+'</button>'+
        '</div></div>';
    }).join('');
    setupLazyPreview();
  }

  function cssFamily(u){return 'pf'+Math.abs(hashCode(u));}
  function hashCode(s){var h=0;for(var i=0;i<s.length;i++){h=((h<<5)-h)+s.charCodeAt(i);h|=0;}return h;}

  function setupLazyPreview(){
    if(observer){observer.disconnect();observer=null;}
    var boxes=Array.prototype.slice.call($('fontList').querySelectorAll('.preview-box'));
    function load(b){if(b.dataset.loaded)return;b.dataset.loaded='1';ensureFont(b.getAttribute('data-url'));}
    if('IntersectionObserver' in window){
      observer=new IntersectionObserver(function(entries){
        entries.forEach(function(en){if(en.isIntersecting){load(en.target);observer.unobserve(en.target);}});
      },{rootMargin:'200px 0px'});
      boxes.forEach(function(b){observer.observe(b);});
    }else boxes.forEach(load);
  }

  function ensureFont(url){
    var fam=cssFamily(url);
    if(loadedFonts[url]){applyFamily(url,fam);return;}
    var st=document.createElement('style');
    st.textContent='@font-face{font-family:"'+fam+'";src:url("'+url.replace(/"/g,'%22')+'") format("truetype");font-weight:normal;font-style:normal;font-display:swap}';
    document.head.appendChild(st);
    loadedFonts[url]=true;
    applyFamily(url,fam);
  }
  function applyFamily(url,fam){
    Array.prototype.forEach.call(document.querySelectorAll('.preview-box'),function(b){
      if(b.getAttribute('data-url')===url)b.style.fontFamily='"'+fam+'",sans-serif';
    });
  }

  function toast(msg){var el=$('toast');el.textContent=msg;el.classList.add('show');clearTimeout(el._t);el._t=setTimeout(function(){el.classList.remove('show');},1800);}

  // ---- 统计（总预览 / 总下载）：免费公共计数服务 Abacus，失败时显示 -- ----
  var STAT_API='https://abacus.jasoncameron.dev';
  var STAT_NS='losfer-uyghur-font';
  function fmtNum(n){try{return Number(n).toLocaleString('en-US');}catch(e){return String(n);}}
  function statReq(mode,key){
    return fetch(STAT_API+'/'+mode+'/'+STAT_NS+'/'+key,{cache:'no-store'})
      .then(function(r){return r.ok?r.json():null;})
      .then(function(d){return d&&typeof d.value==='number'?d.value:(d&&d.error==='Key not found'?0:null);})
      .catch(function(){return null;});
  }
  function setStat(id,v){if(v!=null){var el=$(id);if(el)el.textContent=fmtNum(v);}}
  function initStats(){
    statReq('hit','page_views').then(function(v){setStat('statViews',v);});
    statReq('get','total_downloads').then(function(v){setStat('statDownloads',v);});
  }
  function countDownload(){
    statReq('hit','total_downloads').then(function(v){setStat('statDownloads',v);});
  }
  function copyText(text,btn){
    var done=function(){if(btn){var old=btn.textContent;btn.textContent=t.copied;btn.classList.add('ok');setTimeout(function(){btn.textContent=old;btn.classList.remove('ok');},1500);}toast(t.toastCopied);};
    if(navigator.clipboard&&window.isSecureContext!==false){navigator.clipboard.writeText(text).then(done,function(){fallbackCopy(text,done);});}
    else fallbackCopy(text,done);
  }
  function fallbackCopy(text,done){var ta=document.createElement('textarea');ta.value=text;ta.style.position='fixed';ta.style.opacity='0';document.body.appendChild(ta);ta.select();try{document.execCommand('copy');done();}catch(e){}document.body.removeChild(ta);}

  document.addEventListener('click',function(e){
    var cp=e.target.closest?e.target.closest('.copy-btn.cp'):null;
    var cs=e.target.closest?e.target.closest('.copy-btn.css'):null;
    var dl=e.target.closest?e.target.closest('.copy-btn.dl'):null;
    if(dl){countDownload();}
    if(cp){var rel=cp.getAttribute('data-cp');var base=location.href.split('?')[0].split('#')[0];var full=base.replace(/[^/]*$/,'')+rel;copyText(full,cp);}
    if(cs){copyText(cs.getAttribute('data-css'),cs);}
  });
  $('searchInput').addEventListener('input',function(){if(currentCat)renderFonts(currentCat);});
  document.querySelectorAll('.chip[data-sort]').forEach(function(chip){
    chip.addEventListener('click',function(){
      document.querySelectorAll('.chip[data-sort]').forEach(function(c){c.classList.remove('active');});
      chip.classList.add('active');sortBy=chip.getAttribute('data-sort');if(currentCat)renderFonts(currentCat);
    });
  });
  $('backBtn').addEventListener('click',function(){
    currentCat='';$('fontCard').style.display='none';$('catCard').style.display='block';$('searchInput').value='';renderCats();
  });

  applyLang();
  initStats();
  var pl=$('pageLoading');if(pl){pl.classList.add('hide');setTimeout(function(){if(pl.parentNode)pl.parentNode.removeChild(pl);},400);}
})();
</script>
</body>
</html>
'''.replace('__FONTS_JSON__', FONTS_JSON).replace('__CATS_JSON__', CATS_JSON) \
     .replace('__SEO_DESCRIPTION__', SEO_DESCRIPTION).replace('__SEO_KEYWORDS__', SEO_KEYWORDS) \
     .replace('__SEO_JSONLD__', SEO_JSONLD)

with open(os.path.join(BASE_DIR, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(HTML)

# Generate one static CSS file per font so GitHub Pages can serve real CSS
CSS_DIR = os.path.join(BASE_DIR, 'css')
os.makedirs(CSS_DIR, exist_ok=True)
for f in fonts:
    fam = 'UyghurFont_' + f['path'].replace('/', '_').replace(' ', '_').replace('.', '_')
    url = '../font/' + '/'.join(__import__('urllib.parse', fromlist=['quote']).quote(seg) for seg in f['path'].split('/'))
    css = ("@font-face{font-family:'%s';src:url('%s') format('truetype');"
           "font-weight:normal;font-style:normal;font-display:swap}\n" % (fam, url))
    out = os.path.join(CSS_DIR, f['path'].replace('/', '__') + '.css')
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write(css)

print('Generated index.html:', len(fonts), 'fonts,', len(categories), 'categories')
print('Generated', len(fonts), 'CSS files in css/')
