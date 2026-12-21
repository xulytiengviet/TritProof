import itertools,random,unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"sdk"))
import tritproof as p
class Core(unittest.TestCase):
    def test_b27(self):
        self.assertEqual(len({p.b27_encode(x) for x in p.ALPHABET}),27)
        for s in p.ALPHABET:self.assertEqual(p.b27_decode(p.b27_encode(s)),s)
        for t in itertools.product(range(-1,2),repeat=3):self.assertEqual(p.b27_encode(p.b27_decode(t)),t)
    def test_crt(self):
        for x in range(108):
            self.assertEqual(p.crt_join(*p.crt_split(x)),x)
            for y in range(108):
                a,b=p.crt_split(x);c,d=p.crt_split(y)
                self.assertEqual(p.crt_split((x+y)%108),((a+c)%4,(b+d)%27))
                self.assertEqual(p.crt_split(x*y%108),(a*c%4,b*d%27))
        for a,b in itertools.product(range(4),range(27)):self.assertEqual(p.crt_split(p.crt_join(a,b)),(a,b))
    def test_t5(self):
        for n in range(6):
            for t in itertools.product(range(-1,2),repeat=n):self.assertEqual(p.unpack(p.pack(t),n),t)
        self.assertEqual(p.pack([1,0,-1,1,0]),bytes([196]))
        for b in range(256):
            for n in range(1,6):
                ok=b<243 and b%3**(5-n)==0
                if ok:self.assertEqual(p.pack(p.unpack(bytes([b]),n)),bytes([b]))
                else:
                    with self.assertRaises(ValueError):p.unpack(bytes([b]),n)
    def test_dot(self):
        for x,w in itertools.product(range(-128,128),range(-1,2)):self.assertEqual(p.dot([x],[w]),x*w)
        r=random.Random(27)
        for n in range(100):
            x=r.choices(range(-128,128),k=n);w=r.choices(range(-1,2),k=n)
            self.assertEqual(p.dot(x,w),sum(x[i]*w[i] for i in range(n)))
        self.assertLessEqual(128*p.MAX_DOT,2**31-1)
    def test_registry(self):
        f,r=p.registry([("ja","gia",0),("jia","gia",1)])
        self.assertEqual([r[f[x]] for x in f],list(f))
        with self.assertRaises(ValueError):p.registry([("ja","gia",0),("jia","gia",0)])
    def test_envelope(self):
        for s in ["Việt Nam","Vie\u0323\u0302t","\ufeffA\r\n","😀",""]:
            data=s.encode();pkt=p.encode_lossless(data,"arbitrary")
            self.assertEqual(p.decode_lossless(pkt),data)
            pkt["sha256"]="0"*64
            with self.assertRaises(ValueError):p.decode_lossless(pkt)
        with self.assertRaises(UnicodeDecodeError):p.encode_lossless(b"\xff","")
    def test_mir(self):
        r=random.Random(108)
        def result(e,env):
            try:return p.evaluate(e,env)
            except ValueError:return "overflow"
        for _ in range(1000):
            a=("const",r.choice([-p.LIMIT,p.LIMIT,0,1,2]))
            b=("const",r.choice([-p.LIMIT,p.LIMIT,0,1,2]))
            e=("add",(r.choice(["add","sub","mul"]),a,b),("param",0))
            for x in [-1,0,1,p.LIMIT]:self.assertEqual(result(e,[x]),result(p.fold(e),[x]))
        self.assertEqual(p.fold(("add",("const",2),("const",3))),("const",5))
    def test_bl(self):
        r=random.Random(243)
        for s in [bytes(range(256)),b"a"*65536,"Việt Nam".encode(),b"abc xyz",b"\xff",*(bytes(r.choices(range(256),k=n)) for n in range(1,256))]:
            self.assertEqual(p.bl_decode(p.bl_encode(s),len(s)),s)
        for bad in [b"\x00",b"\x80\x00",b"\x03\xff",b"\x02",b"\x05"]:
            with self.assertRaises(ValueError):p.bl_decode(bad,1)
    def test_reject(self):
        for f,args in [(p.b27_encode,("A",)),(p.crt_join,(4,0)),(p.pack,([2],)),(p.unpack,(b"",1)),(p.dot,([128],[1])),(p.dot,([1],[True]))]:
            with self.assertRaises(ValueError):f(*args)
if __name__=="__main__":unittest.main()
