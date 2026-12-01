s=open('src.html',encoding='utf-8').read()
logo='''<svg viewBox="0 0 40 40" aria-hidden="true"><defs><clipPath id="kolo"><circle cx="20" cy="20" r="19"/></clipPath><clipPath id="ukos"><path d="M20 20h20v20zv20H0zH0V0zV0h20z"/></clipPath></defs><g clip-path="url(#kolo)" transform="rotate(-12 20 20)"><rect x="-10" y="-10" width="60" height="60" fill="#012169"/><path d="M-10-10L50 50M50-10L-10 50" stroke="#fff" stroke-width="8"/><path d="M-10-10L50 50M50-10L-10 50" stroke="#C8102E" stroke-width="3.4" clip-path="url(#ukos)"/><path d="M20-10v60M-10 20h60" stroke="#fff" stroke-width="11"/><path d="M20-10v60M-10 20h60" stroke="#C8102E" stroke-width="6.5"/></g><circle cx="20" cy="20" r="19" fill="none" stroke="#000" stroke-opacity=".12"/></svg>'''
s=s.replace('{{LOGO}}',logo)
s=s.replace('{{BADGE_STYLE}}',open('badge_style.part',encoding='utf-8').read().replace('<style>','').replace('</style>',''))
s=s.replace('{{BADGE_LINK}}',open('badge_link.part',encoding='utf-8').read())
open('index.html','w',encoding='utf-8').write(s)
fav=logo.replace('aria-hidden="true"','xmlns="http://www.w3.org/2000/svg"')
open('img/favicon.svg','w',encoding='utf-8').write(fav)
