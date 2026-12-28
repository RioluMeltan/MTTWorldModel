// Manual R-60 replay gate, launched by browser_r26.py --script browser_r60.cjs.
const fs=require('node:fs');
const [wsUrl,screenshotPath,widthText]=process.argv.slice(2);
const width=Number(widthText);
async function main(){
  const ws=new WebSocket(wsUrl),pending=new Map(),errors=[];
  let nextId=1;
  try {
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
    async function wait(expression){
      const deadline=Date.now()+30000;
      while(Date.now()<deadline){
        if(await evaluate(expression)) return;
        await new Promise(resolve=>setTimeout(resolve,200));
      }
      throw Error('Timed out waiting for '+expression);
    }
    await command('Runtime.enable');await command('Page.enable');
    await command('Emulation.setDeviceMetricsOverride',{width,height:800,deviceScaleFactor:1,mobile:width<600});
    const started=Date.now();
    await wait("document.readyState==='complete' && !!document.getElementById('preset')?.onclick && !!document.getElementById('seal')?.onclick");
    await evaluate("document.getElementById('preset').click();document.getElementById('seal').click()");
    await wait("document.querySelector('main')?.hidden===false && !!document.getElementById('next')?.onclick");
    await evaluate("document.getElementById('next').click()");
    await wait("document.getElementById('economics')?.hidden===false");
    const shown=await evaluate(`fetch('/trace').then(r=>r.json()).then(t=>({
      rationale:t.steps[0].rationale,
      gain:document.getElementById('gain-bits').textContent,
      after:document.getElementById('after-bits').textContent,
      costs:['visual','vacuum','mechanical'].map(key=>document.getElementById('ladder-'+key).textContent),
      analogue:document.getElementById('cost-ladder').textContent.includes('analogue'),
      viewport:innerWidth,scrollWidth:document.documentElement.scrollWidth
    }))`);
    if(shown.gain!==String(shown.rationale.expected_info_bits)||
       shown.after!==String(shown.rationale.expected_entropy_after)||
       shown.costs.join('|')!=='$40.50|$371.81|$1,490.00'||!shown.analogue||
       shown.scrollWidth>shown.viewport||errors.length)
      throw Error('Cost ladder gate failed: '+JSON.stringify({shown,errors}));
    if(screenshotPath){
      const screenshot=await command('Page.captureScreenshot',{format:'png',captureBeyondViewport:true});
      fs.writeFileSync(screenshotPath,Buffer.from(screenshot.data,'base64'));
    }
    console.log(JSON.stringify({gain:shown.gain,after:shown.after,costs:shown.costs,
      analogue:shown.analogue,viewport:shown.viewport,scrollWidth:shown.scrollWidth,
      elapsedMs:Date.now()-started,errors}));
  } finally { ws.close(); }
}
main().catch(error=>{console.error(error);process.exitCode=1;});
