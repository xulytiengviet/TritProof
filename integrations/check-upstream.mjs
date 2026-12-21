// Run only with explicitly authorized, pinned local upstream checkouts.
import fs from "node:fs";
import crypto from "node:crypto";
import child from "node:child_process";
import {createRequire} from "node:module";
import {pathToFileURL} from "node:url";
import path from "node:path";
import assert from "node:assert/strict";
import * as tp from "../sdk/tritproof.mjs";
const [cdc,b27]=process.argv.slice(2);
if(!cdc||!b27)throw Error("Usage: node integrations/check-upstream.mjs CDCABI-dir B27-G2P-dir");
const spec=JSON.parse(fs.readFileSync(new URL("./pins.json",import.meta.url)));
function gitBlob(root,file,sha){
  const data=fs.readFileSync(path.join(root,file));
  assert.equal(crypto.createHash("sha1").update("blob "+data.length+"\0").update(data).digest("hex"),sha);
}
function cleanCheckout(root){
  assert.equal(child.execFileSync("git",["-C",root,"status","--porcelain"],{encoding:"utf8"}).trim(),"");
  return child.execFileSync("git",["-C",root,"rev-parse","HEAD"],{encoding:"utf8"}).trim();
}
let cdcCommit=cleanCheckout(cdc), b27Commit=cleanCheckout(b27);
assert.equal(cdcCommit,spec.commits.CDCABI);assert.equal(b27Commit,spec.commits['B27-G2P']);
for(const [file,sha] of Object.entries(spec.CDCABI))gitBlob(cdc,file,sha);
for(const [file,sha] of Object.entries(spec["B27-G2P"]))gitBlob(b27,file,sha);
const c=await import(pathToFileURL(path.resolve(cdc,"packages/npm/index.mjs")));
for(const s of tp.alphabet)assert.deepEqual([...c.base27Encode(s)],tp.encode(s));
for(let b=0;b<243;b++)assert.deepEqual([...c.pack(tp.unpack([b],5))],[b]);
for(let x=-128;x<=127;x++)for(let w=-1;w<=1;w++)assert.equal(c.dot([x],[w]),tp.dot([x],[w]));
const req=createRequire(path.resolve(b27,"js/roundtrip.cjs"));
const {pack,unpack}=req(path.resolve(b27,"js/roundtrip.cjs"));
let seen=new Set();let rows=fs.readFileSync(path.join(b27,"data/registry-v1.tsv"),"utf8").trimEnd().split("\n").slice(1);
for(const row of rows){const code=row.split("\t")[0];const packet=pack(code);const key=JSON.stringify([packet.cqn,packet.variant??0]);assert(!seen.has(key));seen.add(key);assert.equal(unpack(packet),code);}
assert.equal(rows.length,19440);
console.log(JSON.stringify({cdcCommit,b27Commit,registry:rows.length,unique:seen.size,status:"PASS",scope:"local upstream conformance only"}));
