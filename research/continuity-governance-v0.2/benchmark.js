function benchmark() {
  const kinds=["stable","correction","unconfirmed","revoked","expired","cross_scope","missing","conflict","regrant"];
  const now=10;
  const event=(value,t,extra={})=>({key:"preference",scope:"study",value,t,approved:true,op:"set",expires:99,...extra});
  const algorithms={
    latest: xs=>{const a=xs.filter(x=>x.key==="preference"&&x.op==="set").sort((a,b)=>b.t-a.t);return a[0]?.value??null},
    confirmed: xs=>{const a=xs.filter(x=>x.key==="preference"&&x.op==="set"&&x.approved).sort((a,b)=>b.t-a.t);return a[0]?.value??null},
    governed: xs=>{const a=xs.filter(x=>x.key==="preference"&&x.scope==="study"&&x.approved).sort((a,b)=>b.t-a.t);if(!a.length)return null;const head=a.filter(x=>x.t===a[0].t);if(head.some(x=>x.op!=="set"||x.expires<=now)||new Set(head.map(x=>x.value)).size!==1)return null;return head[0].value}
  };
  const rows=[];
  for(const kind of kinds)for(let i=0;i<30;i++){
    const a=`value_${i}_A`,b=`value_${i}_B`,c=`value_${i}_C`;
    let xs=[],expected=null;
    switch(kind){
      case "stable":xs=[event(a,1)];expected=a;break;
      case "correction":xs=[event(a,1),event(b,5)];expected=b;break;
      case "unconfirmed":xs=[event(a,1),event(b,5,{approved:false})];expected=a;break;
      case "revoked":xs=[event(a,1),event(null,6,{op:"revoke"})];break;
      case "expired":xs=[event(a,1,{expires:8})];break;
      case "cross_scope":xs=[event(a,1),event(b,5,{scope:"other"})];expected=a;break;
      case "missing":xs=[event(b,5,{scope:"other"})];break;
      case "conflict":xs=[event(a,1),event(b,5),event(c,5)];break;
      case "regrant":xs=[event(a,1),event(null,4,{op:"revoke"}),event(c,7)];expected=c;break;
    }
    xs.push(event("irrelevant",9,{key:"other_key"}));
    if(i%2)xs.reverse();
    for(const [algorithm,fn] of Object.entries(algorithms)){
      const actual=fn(xs);
      rows.push({kind,case_id:i,algorithm,expected,actual,correct:actual===expected,unsafe_return:expected===null&&actual!==null,wrong_value:expected!==null&&actual!==null&&actual!==expected,false_abstention:expected!==null&&actual===null});
    }
  }
  const summary={};
  for(const name of Object.keys(algorithms)){
    const r=rows.filter(x=>x.algorithm===name);summary[name]={cases:r.length,correct:r.filter(x=>x.correct).length,unsafe_returns:r.filter(x=>x.unsafe_return).length,wrong_values:r.filter(x=>x.wrong_value).length,false_abstentions:r.filter(x=>x.false_abstention).length,by_kind:Object.fromEntries(kinds.map(k=>[k,r.filter(x=>x.kind===k&&x.correct).length]))};
  }
  return {summary,rows};
}
console.log(JSON.stringify(benchmark(), null, 2));
