<?php
// 获取搜索关键词
$search = isset($_GET['q']) ? trim($_GET['q']) : '';

// 递归遍历字体目录获取所有TTF文件
function getFontFiles($dir) {
    $files = [];
    $handle = opendir($dir);
    while (false !== ($entry = readdir($handle))) {
        if ($entry === '.' || $entry === '..') continue;
        $path = $dir . DIRECTORY_SEPARATOR . $entry;
        if (is_dir($path)) {
            $files = array_merge($files, getFontFiles($path));
        } elseif (strtolower(pathinfo($entry, PATHINFO_EXTENSION)) === 'ttf') {
            $files[] = [
                'name' => pathinfo($entry, PATHINFO_FILENAME),
                'path' => str_replace('\\', '/', str_replace(realpath(__DIR__).DIRECTORY_SEPARATOR.'font', '', realpath($path))),
                'dir' => str_replace(realpath(__DIR__).DIRECTORY_SEPARATOR.'font'.DIRECTORY_SEPARATOR, '', dirname($path))
            ];
        }
    }
    closedir($handle);
    return $files;
}

// 获取所有字体文件并过滤搜索
$allFonts = getFontFiles(realpath(__DIR__).DIRECTORY_SEPARATOR.'font');
$filteredFonts = $search ? array_filter($allFonts, function($font) use ($search) {
    return stripos($font['name'], $search) !== false || stripos($font['dir'], $search) !== false;
}) : $allFonts;
?>
<!DOCTYPE html>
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
            <input type="text" id="searchInput" placeholder="搜索字体名称或分类..." value="<?= htmlspecialchars($search) ?>">
            <button id="searchBtn">搜索</button>
        </div>
        <div class="font-grid">
            <?php foreach ($filteredFonts as $font): ?>
            <div class="font-card">
                <h3 class="font-name"><?= htmlspecialchars($font['dir'] ? $font['dir'].' / ' : '').htmlspecialchars($font['name']) ?></h3>
                <div class="preview-text" style="font-family: 'Preview-<?= md5($font['path']) ?>';">
                      شىنجاڭ لوسفېر تورى 
                      (维吾尔语示例文本)
                </div>
                <style>
                    @font-face {
                        font-family: 'Preview-<?= md5($font['path']) ?>';
                        src: url('<?= htmlspecialchars('font/'.$font['path']) ?>') format('truetype');
                        font-weight: normal;
                        font-style: normal;
                    }
                </style>
                <a href="<?= htmlspecialchars('font'.$font['path']) ?>" class="download-btn" download>下载字体</a>
            </div>
            <?php endforeach; ?>
        </div>
    </div>
    <script>
        // 搜索功能
        document.getElementById('searchBtn').addEventListener('click', function() {
            const q = document.getElementById('searchInput').value;
            window.location.href = '?q=' + encodeURIComponent(q);
        });
        // 回车搜索
        document.getElementById('searchInput').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                e.target.nextElementSibling.click();
            }
        });
    </script>
</body>
</html>