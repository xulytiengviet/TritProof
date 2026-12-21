"""TritProof reference profile 1.0; CDCABI arithmetic, not a replacement ABI."""
import hashlib, json, re
ALPHABET = "abcdefghijklmnopqrstuvwxyz "
MAX_DOT = 16_777_215
def integer(v, lo, hi):
    if type(v) is not int or not lo <= v <= hi:
        raise ValueError("outside domain")
    return v
def b27_encode(s):
    if type(s) is not str or len(s) != 1 or s not in ALPHABET: raise ValueError("symbol")
    d = ALPHABET.index(s)
    return (d//9-1, d//3%3-1, d%3-1)
def b27_decode(t):
    if len(t)!=3: raise ValueError("tryte length")
    a,b,c = (integer(x,-1,1) for x in t)
    return ALPHABET[13+9*a+3*b+c]
def crt_split(x):
    integer(x,0,107)
    return x%4,x%27
def crt_join(a,b):
    return (81*integer(a,0,3)+28*integer(b,0,26))%108
def pack(t):
    out=bytearray()
    for i in range(0,len(t),5):
        d=0
        for x in t[i:i+5]: d=3*d+integer(x,-1,1)+1
        out.append(d*3**(5-len(t[i:i+5])))
    return bytes(out)
def unpack(data,n):
    if type(n) is not int or n<0 or len(data)!=(n+4)//5: raise ValueError("length")
    out=[]
    for b in data:
        integer(b,0,242)
        out.extend(b//3**i%3-1 for i in range(4,-1,-1))
    if any(x!=-1 for x in out[n:]): raise ValueError("padding")
    return tuple(out[:n])
def dot(x,w):
    if len(x)!=len(w) or len(x)>MAX_DOT: raise ValueError("length")
    return sum(integer(a,-128,127)*integer(b,-1,1) for a,b in zip(x,w))
def registry(rows):
    """Validate a finite CVNSS transport registry (code, spelling, variant)."""
    forward,reverse={},{}
    for code,cqn,v in rows:
        if type(code) is not str or not re.fullmatch("[a-z]{1,6}",code) or type(cqn) is not str or not cqn: raise ValueError("registry")
        integer(v,0,2**31-1)
        key=(cqn,v)
        if code in forward or key in reverse: raise ValueError("collision")
        forward[code]=key; reverse[key]=code
    if not forward: raise ValueError("empty registry")
    return forward,reverse
def encode_lossless(raw, projection):
    """Lossless reference envelope: retains all original bytes, not compression."""
    if type(raw) is not bytes or type(projection) is not str: raise ValueError("payload")
    raw.decode("utf-8",errors="strict")
    return {"v":1,"projection":projection,"raw":raw.hex(),"sha256":hashlib.sha256(raw).hexdigest()}
def decode_lossless(packet):
    if type(packet) is not dict or set(packet)!={"v","projection","raw","sha256"} or type(packet["v"]) is not int or packet["v"]!=1 or type(packet["projection"]) is not str: raise ValueError("packet")
    h=packet["raw"]
    if type(h) is not str or not re.fullmatch("(?:[0-9a-f]{2})*",h): raise ValueError("raw")
    raw=bytes.fromhex(h);raw.decode("utf-8",errors="strict")
    if hashlib.sha256(raw).hexdigest()!=packet["sha256"]: raise ValueError("digest")
    return raw
# Checked scalar MIR: integer result or raises on any intermediate overflow.
LIMIT=2147483647
def evaluate(expr, env):
    op=expr[0]
    if op=="const": return integer(expr[1],-LIMIT,LIMIT)
    if op=="param": return integer(env[integer(expr[1],0,len(env)-1)],-LIMIT,LIMIT)
    if op=="neg": return integer(-evaluate(expr[1],env),-LIMIT,LIMIT)
    if op not in ("add","sub","mul"): raise ValueError("opcode")
    a,b=evaluate(expr[1],env),evaluate(expr[2],env)
    return integer({"add":lambda:a+b,"sub":lambda:a-b,"mul":lambda:a*b}[op](),-LIMIT,LIMIT)
def fold(e):
    op=e[0]
    if op in ("const","param"): return e
    if op not in ("neg","add","sub","mul"): raise ValueError("opcode")
    node=(op,*(fold(x) for x in e[1:]))
    if all(x[0]=="const" for x in node[1:]):
        try: return ("const",evaluate(node,[]))
        except ValueError: pass
    return node

# BLT1 B27/T5 segment transform (uncompressed modes only, not full BL archive).
MAX_CHUNK=65536
def uvar(n):
    integer(n,0,2**32-1); out=bytearray()
    while n>=128:
        out.append((n&127)|128);n>>=7
    out.append(n);return bytes(out)
def read_uvar(data,pos):
    n=0;start=pos
    for i in range(5):
        if pos>=len(data): raise ValueError("truncated varint")
        b=data[pos];pos+=1;n|=(b&127)<<(7*i)
        if b<128:
            if n>2**32-1 or data[start:pos]!=uvar(n): raise ValueError("varint")
            return n,pos
    raise ValueError("varint overflow")
def bl_encode(data):
    if type(data) is not bytes or not 1<=len(data)<=MAX_CHUNK: raise ValueError("chunk")
    out=bytearray();i=0
    while i<len(data):
        tag=int(chr(data[i]) in ALPHABET);j=i+1
        while j<len(data) and int(chr(data[j]) in ALPHABET)==tag:j+=1
        out+=uvar(2*(j-i)+tag)
        out+=pack([t for b in data[i:j] for t in b27_encode(chr(b))]) if tag else data[i:j]
        i=j
    return bytes(out)
def bl_decode(data,expected):
    integer(expected,1,MAX_CHUNK)
    if type(data) is not bytes or len(data)>3*expected: raise ValueError("segment limit")
    out=bytearray();i=0
    while i<len(data):
        head,i=read_uvar(data,i);n,tag=divmod(head,2)
        if not n or n>expected-len(out):raise ValueError("span length")
        size=(3*n+4)//5 if tag else n
        if size>len(data)-i:raise ValueError("truncated span")
        span=data[i:i+size];i+=size
        if tag:
            t=unpack(span,3*n)
            out.extend(ord(b27_decode(t[j:j+3])) for j in range(0,len(t),3))
        else:out.extend(span)
    if len(out)!=expected:raise ValueError("size")
    return bytes(out)
