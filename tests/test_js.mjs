import assert from 'node:assert/strict';
import * as p from '../sdk/tritproof.mjs';
let count=0;
for(const s of p.alphabet){assert.equal(p.decode(p.encode(s)),s);count++}
for(let x=0;x<108;x++){assert.equal(p.join(...p.split(x)),x);count++}
for(let b=0;b<256;b++)for(let n=1;n<=5;n++){
  if(b<243&&b%3**(5-n)===0)assert.deepEqual([...p.pack(p.unpack([b],n))],[b]);
  else assert.throws(()=>p.unpack([b],n));
  count++;
}
for(let x=-128;x<=127;x++)for(let w=-1;w<=1;w++){assert.equal(p.dot([x],[w]),x*w+0);count++}
assert.throws(()=>p.pack([2]));assert.throws(()=>p.join(4,0));assert.throws(()=>p.dot([1],[true]));
console.log("JS parity:",count,"cases passed + rejection");
