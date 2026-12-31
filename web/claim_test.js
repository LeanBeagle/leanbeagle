const C=require('./claim.js'),assert=require('assert');(async()=>{
const find={repo:'a/b',old:'1',new:'2',promise:'OnlyOwner ∀',what:'gone'};
const r=await C.make(find);assert(/^leanbeagle:claim:1:[0-9a-f]{64}:[0-9a-f]{64}$/.test(r.memo));
const p=await C.open(JSON.parse(JSON.stringify(r)),'github.com/me');const text=JSON.stringify(p);assert(!text.includes(r.seed),'the secret stays home');
let c=await C.check(JSON.parse(text));assert(c.signed&&c.memo===r.memo);
const bad=async f=>{const q=JSON.parse(text);f(q);try{const c=await C.check(q);return !(c.signed&&c.memo===r.memo)}catch{return true}};
assert(await bad(q=>q.credit='someone else'));assert(await bad(q=>q.find.what='x'));assert(await bad(q=>q.find.promise='Y'));assert(await bad(q=>q.signature[3]=q.signature[4]));assert(await bad(q=>q.signature.pop()));assert(await bad(q=>q.root='00'.repeat(32)));assert(await bad(q=>q.salt='00'.repeat(32)));assert(await bad(q=>q.signature=null));
// the checksum: moving a digit up a chain must break it; digits never all grow
for(let i=0;i<40;i++){const k=await C._.newKey(),m='m'+i,s=await C._.sign(k,m);assert(await C._.verify(k.root,k.salt,m,s));assert(!await C._.verify(k.root,k.salt,m+'!',s));
 const a=await C._.digits(k.root,k.salt,m),b=await C._.digits(k.root,k.salt,m+'!');assert(a.length===67&&a.every(x=>x>=0&&x<16));assert(b.some((x,j)=>x<a[j]),'no message is covered by the signature of another')}
const blob=JSON.stringify(p).length;console.log('claim tests pass; proof file',blob,'bytes');
})().catch(e=>{console.error(e);process.exit(1)})
