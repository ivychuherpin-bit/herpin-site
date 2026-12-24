import markdown, re, pathlib
here=pathlib.Path(__file__).parent; out=here.parent
HEAD='''<!DOCTYPE html>
<html lang="zh-Hant-TW">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}｜Her pin</title>
  <link rel="icon" href="img/favicon.png">
  <link rel="apple-touch-icon" href="img/apple-touch-icon.png">
  <link rel="stylesheet" href="style.css">
</head>
<body>
<header class="nav"><div class="wrap">
  <a class="brand" href="index.html"><img src="img/logo.png" alt="">Her pin</a>
  <nav class="nav-links"><a href="index.html">首頁</a><a href="privacy.html">隱私權政策</a><a href="terms.html">使用條款</a><a href="support.html">客服</a></nav>
</div></header>
<main class="wrap"><article class="doc">
<div class="lang-jump"><a href="#zh">中文</a><a href="#en">English</a></div>
'''
FOOT='''</article></main>
<footer><div class="wrap">
  <div><b style="color:var(--navy)">阿鵝有限公司 Her Co., Ltd.</b><br>302 新竹縣竹北市自強南路 8 號 8 樓之 9</div>
  <div class="foot-links"><a href="privacy.html">隱私權政策</a><a href="terms.html">使用條款</a><a href="support.html">客服與常見問題</a></div>
</div></footer>
</body>
</html>
'''
for name,title in [('privacy','隱私權政策'),('terms','使用條款'),('support','客服與常見問題')]:
    md=(here/f'{name}.md').read_text(encoding='utf-8')
    html=markdown.markdown(md,extensions=['tables','attr_list'])
    (out/f'{name}.html').write_text(HEAD.format(title=title)+html+FOOT,encoding='utf-8')
print('built')
