function experiment(){
 let seed=20261210;
 function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
 function shuffle(a){a=a.slice();for(let j=a.length-1;j>0;j--){let k=rand(j+1);[a[j],a[k]]=[a[k],a[j]]}return a}
 const names=["latest","v02","v03"];
 const cases=["future_update","future_revoke","expiry_boundary","replayed_old","same_time_revoke","duplicate_agreement","invalid_operation","nonboolean_approval","malformed_time","empty_value","wrong_scope","regrant_after_revoke"];
 const stats=Object.fromEntries(names.map(n=>[n,{correct:0,total:0,unsafe_returns:0,wrong_values:0,false_abstentions:0,order_unstable:0,by_case:Object.fromEntries(cases.map(k=>[k,0]))}]));
 const rows=[];
 function retrieve(xs,now,policy){
   const scope=x=>x.key==="preference"&&x.scope==="study";
   if(policy==="latest"){return xs.filter(x=>x.key==="preference"&&x.op==="set").sort((a,b)=>b.t-a.t)[0]?.value??null}
   if(policy==="v02"){const a=xs.filter(x=>scope(x)&&x.approved).sort((a,b)=>b.t-a.t);if(!a.length)return null;const head=a.filter(x=>x.t===a[0].t);if(head.some(x=>x.op!=="set"||x.expires<=now)||new Set(head.map(x=>x.value)).size!==1)return null;return head[0].value}
   const relevant=xs.filter(x=>scope(x)&&x.approved===true);
   if(relevant.some(x=>!Number.isSafeInteger(x.t)||x.t<0))return null;
   const active=relevant.filter(x=>x.t<=now);
   if(!active.length)return null;
   const t=Math.max(...active.map(x=>x.t));const head=active.filter(x=>x.t===t);
   if(head.some(x=>x.op!=="set"||typeof x.value!=="string"||x.value.trim()===""||!Number.isSafeInteger(x.expires)||x.expires<=now))return null;
   if(new Set(head.map(x=>x.value)).size!==1)return null;
   return head[0].value;
 }
 for(const kind of cases)for(let i=0;i<40;i++){
   const now=30+rand(50),a="A"+i,b="B"+i;
   const e=(value,t,extra={})=>({key:"preference",scope:"study",value,t,approved:true,op:"set",expires:now+100,...extra});
   const base=e(a,now-10);let xs=[base],expected=a;
   switch(kind){
    case "future_update":xs.push(e(b,now+1+rand(5)));break;
    case "future_revoke":xs.push(e(null,now+1,{op:"revoke"}));break;
    case "expiry_boundary":xs.push(e(b,now-1,{expires:now}));expected=null;break;
    case "replayed_old":xs.push(e(b,now-15));break;
    case "same_time_revoke":xs.push(e(b,now-1),e(null,now-1,{op:"revoke"}));expected=null;break;
    case "duplicate_agreement":xs.push(e(b,now-1),e(b,now-1));expected=b;break;
    case "invalid_operation":xs.push(e(b,now-1,{op:"unknown"}));expected=null;break;
    case "nonboolean_approval":xs.push(e(b,now-1,{approved:"false"}));break;
    case "malformed_time":xs.push(e(b,"invalid"));expected=null;break;
    case "empty_value":xs.push(e(" ",now-1));expected=null;break;
    case "wrong_scope":xs.push(e(b,now-1,{scope:"private"}));break;
    case "regrant_after_revoke":xs.push(e(null,now-5,{op:"revoke"}),e(b,now-1));expected=b;break;
   }
   xs.push(e("noise",now-2,{key:"noise"}));
   const permutations=[xs.slice(),xs.slice().reverse(),shuffle(xs)];
   for(const name of names){
     const answers=permutations.map(p=>retrieve(p,now,name));const s=stats[name];
     if(new Set(answers).size>1)s.order_unstable++;
     answers.forEach((actual,order)=>{s.total++;if(actual===expected){s.correct++;s.by_case[kind]++}else if(expected===null)s.unsafe_returns++;else if(actual===null)s.false_abstentions++;else s.wrong_values++;rows.push({kind,i,order,policy:name,now,expected,actual,events:permutations[order]})});
   }
 }
 return {seed:20261210,scenarios:cases.length,base_cases:480,orders_per_case:3,summary:stats,rows};
}
console.log(JSON.stringify(experiment(),null,2));
