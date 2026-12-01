"""Comprueba HTML, assets y fragmentos del recorrido servido bajo una subruta."""
from collections import deque
from html.parser import HTMLParser
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urldefrag, urljoin, urlsplit
from urllib.request import urlopen

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]
        self.ids=set()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.add(a['id'])
        for attr in ('href','src','poster'):
            if a.get(attr): self.links.append(a[attr])

def main(base):
    base=base.rstrip('/')+'/'
    queue=deque([base])
    seen={}
    errors=[]
    fragments=[]
    html=0
    while queue:
        url=queue.popleft()
        if url in seen: continue
        seen[url]=set()
        try:
            with urlopen(url,timeout=10) as response:
                data=response.read()
                kind=response.headers.get_content_type()
                if not response.url.startswith(base):
                    errors.append(f'Fuera de subruta: {response.url}')
        except (HTTPError,URLError) as error:
            errors.append(f'{url}: {error}')
            continue
        links=[]
        if kind in ('text/html','image/svg+xml'):
            p=Page();p.feed(data.decode('utf-8'));links=p.links;seen[url]=p.ids
            if kind=='text/html': html+=1
        elif kind=='text/css':
            links=re.findall(r'url\(\s*[\"\']?([^\"\')\s]+)',data.decode('utf-8'))
        for link in links:
            if link.startswith(('data:','mailto:','tel:','javascript:')): continue
            target,fragment=urldefrag(urljoin(url,link))
            if not target.startswith(base):
                errors.append(f'Enlace fuera de subruta: {url} -> {target}')
                continue
            if fragment: fragments.append((target,fragment))
            queue.append(target)
    for target,fragment in fragments:
        if fragment not in seen.get(target,set()): errors.append(f'Fragmento inexistente: {target}#{fragment}')
    print(f'Páginas HTML: {html}')
    print(f'URLs locales comprobadas: {len(seen)}')
    print(f'404 / enlaces o fragmentos rotos: {len(set(errors))}')
    for error in sorted(set(errors)): print(error)
    return bool(errors)

if __name__=='__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:38491/tienda-ev-demo/'))
