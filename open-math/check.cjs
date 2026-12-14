// Run with Node.js 18+ in this folder. No packages or network needed.
const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const source=fs.readFileSync(__dirname+'/Open-Math.html','utf8').split('<script>')[1].split('</script>')[0];
new vm.Script(source);
const api={};
vm.runInNewContext(source.split('// Interface')[0]+';this.make=problems;this.parse=parseNum',api);
for(const text of ['',' ', '1e2','+1','1.5','-1','১a','NaN','০০০০০০০'])assert.equal(api.parse(text),null);
assert.equal(api.parse(' ০ '),0);assert.equal(api.parse('১২3৪৫৬'),123456);
let sets=0;
for(let t=0;t<6;t++)for(let l=0;l<3;l++)for(let n=1;n<=9999;n++){
 const rows=api.make(t,l,n);
 assert.equal(rows.length,8);assert.equal(new Set(rows.map(x=>[x.kind,x.a,x.b].join('/'))).size,8);
 if(n===1||n===9999)assert.deepEqual(rows,api.make(t,l,n));
 rows.forEach(({kind,a,b,result},i)=>{
  assert.equal(kind,t===5?i%5:t);
  assert(Number.isInteger(result)&&result>=0&&b>0);
  assert.equal(result,[a+b,a-b,a*b,a/b,a-b][kind]);
  if(kind===4)assert(a>b);
 });
 sets++;
}
console.log(sets+' sets checked, '+sets*8+' question positions. Sets can overlap.');
