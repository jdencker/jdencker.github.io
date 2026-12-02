from pathlib import Path
import html,re
root=Path(__file__).resolve().parents[1]
source=(root/'docs/black-relay/retrospective.md').read_text()
labels=['Introduction','Agent-First Documentation','Integration','Deployment','Reflections']
ids=['introduction','documentation','integration','deployment','reflections']
chunks=re.split(r'^## (.+)$',source,flags=re.M)
title,opening=chunks[0].split('\n',1)
sections=[('Introduction',opening)]+[(chunks[i],chunks[i+1]) for i in range(1,len(chunks),2)]
def inline(t):
 t=html.escape(t,quote=False)
 t=re.sub(r'`([^`]+)`',r'<code>\1</code>',t)
 return re.sub(r'\[([^\]]+)\]\((https?://[^\s)]+)\)',r'<a href="\2">\1</a>',t)
nav='\n'.join(f'          <a class="navlinks" href="#{id}">{label}</a>' for id,label in zip(ids,labels))
body=[]
for (heading,text),id in zip(sections,ids):
 h=f'<h2 id="{id}-title">{html.escape(heading)}</h2>'
 if id=='introduction':h=f'<h2 class="sr-only" id="{id}-title">Introduction</h2>'
 paras='\n'.join('          <p>'+inline(p.strip().replace('\n',' '))+'</p>' for p in re.split(r'\n\s*\n',text.strip()) if p.strip())
 body.append(f'        <section id="{id}" aria-labelledby="{id}-title">\n          {h}\n{paras}\n        </section>')
out='''<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="robots" content="noindex">
    <meta name="description" content="Jonathan Dencker’s Black Relay 2026 technical journal on agent-first documentation, remote-team integration, and preparing a safehouse system for deployment.">
    <title>Building the Black Relay Detection Stack — Jonathan Dencker</title>
    <link rel="icon" type="image/svg+xml" href="../../../assets/images/favicon.svg">
    <link rel="stylesheet" href="../../../assets/css/styles.css">
    <link rel="stylesheet" href="../../../assets/css/case-study.css">
    <link rel="stylesheet" href="../../../assets/css/retrospective.css">
  </head>
  <body>
    <a class="skip-link" href="#main-content">Skip to main content</a>
    <header class="site-header retrospective-header">
      <div class="header-inner">
        <a class="btn-resume" href="../">← Black Relay</a>
        <a class="brand" href="#main-content"><span class="brand-name">Jon Dencker</span></a>
      </div>
    </header>
    <main class="retrospective-main" id="main-content" tabindex="-1">
      <header class="case-hero retrospective-hero">
        <div class="eyebrow">Technical Journal · Black Relay 2026</div>
        <h1>Building the Black Relay Detection Stack</h1>
        <p class="retrospective-byline">Jonathan Dencker · 14 minute read</p>
      </header>
      <div class="retrospective-layout">
        <nav class="site-nav retrospective-contents" aria-label="Article sections">
          <span class="retrospective-contents-label">In this article</span>
'''+nav+'''
        </nav>
        <article class="retrospective-prose" aria-label="Black Relay technical journal">
'''+ '\n'.join(body)+'''
          <p class="retrospective-return"><a href="../#artifacts">Explore the architecture and project artifacts →</a></p>
        </article>
      </div>
    </main>
    <footer class="site-footer">
      <div class="foot-inner"><div class="foot-bottom"><span>© 2026 Jonathan Dencker</span><a href="../">Return to Black Relay 2026 →</a></div></div>
    </footer>
    <script type="module" src="../../../assets/js/scrollspy.js"></script>
  </body>
</html>
'''
(root/'case-studies/black-relay/retrospective/index.html').write_text(out)
