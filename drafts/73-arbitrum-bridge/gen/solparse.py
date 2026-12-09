import re
def strip_comments(src):
    out=[];i=0;n=len(src)
    while i<n:
        c=src[i]
        if src.startswith('//',i):
            j=src.find('\n',i); i=n if j<0 else j
        elif src.startswith('/*',i):
            j=src.find('*/',i+2); i=n if j<0 else j+2; out.append(' ')
        elif c in '"\'':
            j=i+1
            while j<n and src[j]!=c:
                if src[j]=='\\': j+=1
                j+=1
            out.append(src[i:j+1]); i=j+1
        else:
            out.append(c); i+=1
    return ''.join(out)
def norm(src):
    return re.sub(r'\s+',' ',strip_comments(src)).strip()
def body(src,name):
    """Text of `contract|library|interface name ... { ... }` (declaration line through closing brace)."""
    m=re.search(r'^[ \t]*(?:abstract\s+)?(?:contract|library|interface)\s+'+re.escape(name)+r'\b',src,re.M)
    if not m: return None
    i=src.index('{',m.end()); depth=0; j=i; n=len(src)
    while j<n:
        if src.startswith('//',j):
            k=src.find('\n',j); j=n if k<0 else k; continue
        if src.startswith('/*',j):
            k=src.find('*/',j+2); j=n if k<0 else k+2; continue
        c=src[j]
        if c in '"\'':
            k=j+1
            while k<n and src[k]!=c:
                if src[k]=='\\': k+=1
                k+=1
            j=k+1; continue
        if c=='{': depth+=1
        elif c=='}':
            depth-=1
            if depth==0: return src[m.start():j+1].strip()
        j+=1
    return None
