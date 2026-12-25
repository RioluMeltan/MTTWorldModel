// A30: complete live demo path, launched by browser_r26.py --script browser_a30.cjs --budget 4.
const [wsUrl, screenshotPath, widthText] = process.argv.slice(2);
const width = Number(widthText);
let activeSocket;
async function main(){
  const ws=activeSocket=new WebSocket(wsUrl),pending=new Map(),errors=[];
  let nextId=1;
  ws.onmessage=event=>{
    const message=JSON.parse(event.data);
    if(message.id&&pending.has(message.id)){pending.get(message.id)(message);pending.delete(message.id);}
    if(message.method==='Runtime.exceptionThrown') errors.push(message.params.exceptionDetails.text);
    if(message.method==='Runtime.consoleAPICalled'&&message.params.type==='error')
      errors.push(message.params.args.map(arg=>arg.value||arg.description).join(' '));
  };
  await new Promise((resolve,reject)=>{ws.onopen=resolve;ws.onerror=reject;});
  async function command(method,params={}){
    const id=nextId++;
    const response=new Promise(resolve=>pending.set(id,resolve));
    ws.send(JSON.stringify({id,method,params}));
    const result=await response;
    if(result.error) throw Error(JSON.stringify(result.error));
    return result.result;
  }
  async function evaluate(expression){
    const result=await command('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});
    if(result.exceptionDetails) throw Error(result.exceptionDetails.text);
    return result.result.value;
  }
  async function wait(expression,timeoutMs=60000){
    const deadline=Date.now()+timeoutMs;
    while(Date.now()<deadline){
      if(await evaluate(expression)) return;
      await new Promise(resolve=>setTimeout(resolve,200));
    }
    throw Error('Timed out waiting for '+expression);
  }
  await command('Runtime.enable');await command('Page.enable');
  await command('Emulation.setDeviceMetricsOverride',{width,height:800,deviceScaleFactor:1,mobile:false});
  const started=Date.now();
  await wait("document.readyState==='complete' && !!document.getElementById('preset')?.onclick");
  await evaluate("document.getElementById('preset').click();document.getElementById('seal').click()");
  await wait("!document.querySelector('main').hidden && document.getElementById('truth').hidden");
  const sealed=await evaluate("fetch('/trace').then(r=>r.json()).then(t=>({steps:t.steps.length,revision:t.meta.revision,hasTruth:['peg','wall','friction','slot'].some(word=>JSON.stringify(t).includes(word))}))");
  if(sealed.steps!==4||sealed.hasTruth) throw Error('Expected a sealed four-launch preset');
  for(let i=0;i<sealed.steps;i++) await evaluate("document.getElementById('next').click()");
  await wait("!document.getElementById('challenge').hidden && document.getElementById('next').textContent==='Test prediction'");
  await evaluate("document.getElementById('next').click();document.getElementById('predict').click()");
  await wait("document.getElementById('predict').textContent==='Run probe'");
  const committed=await evaluate("fetch('/trace').then(r=>r.json()).then(t=>!!t.meta.pending && !t.meta.pending.actual)");
  if(!committed) throw Error('Prediction was not committed before the probe ran');
  await evaluate("document.getElementById('predict').click()");
  await wait("document.getElementById('forecast').textContent.includes('Actual') && !document.getElementById('change').disabled");
  await evaluate("document.getElementById('change').click()");
  await wait("document.getElementById('position').textContent==='Probe 5 / 8'");
  const changed=await evaluate("fetch('/trace').then(r=>r.json()).then(t=>({steps:t.steps.length,changedAt:t.changed_at,detectedAt:t.detected_at,recoveredAt:t.recovered_at,invalid:t.meta.invalid_steps,hasTruth:['peg','wall','friction','slot'].some(word=>JSON.stringify(t).includes(word))}))");
  if(changed.steps!==8||changed.changedAt!==4||changed.detectedAt!==5||changed.recoveredAt!==8||!changed.invalid.includes(5)||changed.hasTruth)
    throw Error('Change and recovery trace is incorrect: '+JSON.stringify(changed));
  for(let i=0;i<3;i++) await evaluate("document.getElementById('next').click()");
  await wait("document.getElementById('position').textContent==='Probe 8 / 8'");
  await evaluate("document.getElementById('next').click()");
  await wait("!document.getElementById('truth').hidden && document.getElementById('title').textContent==='Box opened'");
  await evaluate("document.querySelector('#results summary').click()");
  const revealed=await evaluate("({tableOpen:document.getElementById('results').open,rows:document.querySelectorAll('#results table tr').length,viewport:innerWidth,scrollWidth:document.documentElement.scrollWidth})");
  const elapsedMs=Date.now()-started;
  if(!revealed.tableOpen||revealed.rows<2||revealed.viewport!==width||revealed.scrollWidth>revealed.viewport||elapsedMs>90000||errors.length)
    throw Error('Live demo gate failed: '+JSON.stringify({revealed,elapsedMs,errors}));
  console.log(JSON.stringify({sealed,committed,changed,revealed,elapsedMs,errors}));
  ws.close();
}
main().catch(error=>{console.error(error);process.exitCode=1;}).finally(()=>activeSocket?.close());
