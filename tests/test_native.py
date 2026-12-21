import ctypes as c, itertools, subprocess, sys, tempfile, os
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/"sdk"))
import tritproof as p
with tempfile.TemporaryDirectory() as tmp:
    lib=Path(tmp)/"tp.so"
    subprocess.run([os.getenv("CC","cc"),"-std=c99","-Wall","-Wextra","-Werror","-shared","-fPIC",str(root/"sdk/tritproof.c"),"-o",str(lib)],check=True)
    f=c.CDLL(str(lib))
    for name,args in {"tp_b27_decode":[c.POINTER(c.c_int8),c.POINTER(c.c_uint8)],"tp_crt_join":[c.c_uint,c.c_uint,c.POINTER(c.c_uint)],"tp_t5_encode":[c.POINTER(c.c_int8),c.c_size_t,c.POINTER(c.c_uint8)],"tp_t5_decode":[c.c_uint8,c.c_size_t,c.POINTER(c.c_int8)],"tp_dot":[c.POINTER(c.c_int8),c.POINTER(c.c_int8),c.c_size_t,c.POINTER(c.c_int32)]}.items():
        getattr(f,name).argtypes=args;getattr(f,name).restype=c.c_int
    count=0
    for t in itertools.product(range(-1,2),repeat=3):
        out=c.c_uint8(255);assert f.tp_b27_decode((c.c_int8*3)(*t),c.byref(out))==0 and p.ALPHABET[out.value]==p.b27_decode(t);count+=1
    for a,b in itertools.product(range(4),range(27)):
        out=c.c_uint();assert f.tp_crt_join(a,b,c.byref(out))==0 and out.value==p.crt_join(a,b);count+=1
    for b,n in itertools.product(range(256),range(1,6)):
        out=(c.c_int8*5)(*([99]*5));rc=f.tp_t5_decode(b,n,out)
        try:t=p.unpack(bytes([b]),n)
        except ValueError:assert rc!=0 and list(out)==[99]*5
        else:
            assert rc==0 and tuple(out[:n])==t
            enc=c.c_uint8();assert f.tp_t5_encode(out,n,c.byref(enc))==0 and enc.value==b
        count+=1
    for x,w in itertools.product(range(-128,128),range(-1,2)):
        out=c.c_int32();assert f.tp_dot((c.c_int8*1)(x),(c.c_int8*1)(w),1,c.byref(out))==0 and out.value==p.dot([x],[w]);count+=1
    out=c.c_int32(123);assert f.tp_dot((c.c_int8*1)(1),(c.c_int8*1)(2),1,c.byref(out))!=0 and out.value==123
    print(f"Native C parity: {count} cases passed + rejection")
