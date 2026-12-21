export const alphabet="abcdefghijklmnopqrstuvwxyz ";
function int(x,l,h){if(!Number.isSafeInteger(x)||x<l||x>h)throw RangeError("domain");return x}
export function encode(s){if(typeof s!=="string"||s.length!==1||!alphabet.includes(s))throw RangeError("symbol");let d=alphabet.indexOf(s);return [Math.floor(d/9)-1,Math.floor(d/3)%3-1,d%3-1]}
export function decode(t){if(t.length!==3)throw RangeError("tryte");return alphabet[13+9*int(t[0],-1,1)+3*int(t[1],-1,1)+int(t[2],-1,1)]}
export function split(x){int(x,0,107);return [x%4,x%27]}
export function join(a,b){return (81*int(a,0,3)+28*int(b,0,26))%108}
export function pack(t){let r=[];for(let i=0;i<t.length;i+=5){let d=0;for(let j=0;j<5;j++)d=3*d+(i+j<t.length?int(t[i+j],-1,1)+1:0);r.push(d)}return Uint8Array.from(r)}
export function unpack(b,n){int(n,0,Number.MAX_SAFE_INTEGER);if(b.length!==Math.ceil(n/5))throw RangeError("length");let r=[];for(const d of b){int(d,0,242);for(let j=4;j>=0;j--)r.push(Math.floor(d/3**j)%3-1)}if(r.slice(n).some(x=>x!==-1))throw RangeError("padding");return r.slice(0,n)}
export function dot(x,w){if(x.length!==w.length||x.length>16777215)throw RangeError("length");let s=0;for(let i=0;i<x.length;i++)s+=int(x[i],-128,127)*int(w[i],-1,1);return s}
