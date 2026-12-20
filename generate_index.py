#!/usr/bin/env python3
"""Generate a static index.html for GitHub Pages from the font directory."""
import os, json, html

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(BASE_DIR, 'font')

fonts = []
for root, dirs, files in os.walk(FONT_DIR):
    for f in files:
        if f.lower().endswith('.ttf'):
            full = os.path.join(root, f)
            rel = os.path.relpath(full, FONT_DIR).replace(os.sep, '/')
            fonts.append({
                'name': os.path.splitext(f)[0],
                'dir': os.path.dirname(rel),
                'path': rel,
            })
fonts.sort(key=lambda x: (x['dir'].lower(), x['name'].lower()))

fonts_json = json.dumps(fonts, ensure_ascii=False, separators=(',', ':'))

HTML = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>维吾尔语字体库 - 免费下载</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div class="container">
        <h1 class="header">维吾尔语字体库</h1>
        <div class="search-box">
            <input type="text" id="searchInput" placeholder="搜索字体名称或分类...">
            <button id="searchBtn">搜索</button>
        </div>
        <div class="font-grid" id="fontGrid"></div>
    </div>
    <script>
        const FONTS = __FONTS_JSON__;
        const grid = document.getElementById('fontGrid');
        const input = document.getElementById('searchInput');

        function esc(s) {
            return String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
        }

        function safeUrl(path) {
            return path.split('/').map(encodeURIComponent).join('/');
        }

        function render(list) {
            grid.innerHTML = list.map(font => {
                const family = 'Preview-' + font.path.replace(/[^a-zA-Z0-9]/g, '_');
                const label = (font.dir ? font.dir + ' / ' : '') + font.name;
                const url = 'font/' + safeUrl(font.path);
                return `<div class="font-card">
                    <h3 class="font-name">${esc(label)}</h3>
                    <div class="preview-text" style="font-family:'${family}'">
                        شىنجاڭ لوسفېر تورى (维吾尔语示例文本)
                    </div>
                    <style>@font-face{font-family:'${family}';src:url('${url}') format('truetype');font-weight:normal;font-style:normal;}</style>
                    <a href="${url}" class="download-btn" download>下载字体</a>
                </div>`;
            }).join('');
        }

        function doSearch() {
            const q = input.value.trim().toLowerCase();
            render(FONTS.filter(f => !q || f.name.toLowerCase().includes(q) || f.dir.toLowerCase().includes(q)));
        }

        document.getElementById('searchBtn').addEventListener('click', doSearch);
        input.addEventListener('keypress', e => { if (e.key === 'Enter') doSearch(); });
        render(FONTS);
    </script>
</body>
</html>
'''.replace('__FONTS_JSON__', fonts_json)

with open(os.path.join(BASE_DIR, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(HTML)

print('Generated index.html with', len(fonts), 'fonts')
