// Manual R-26 browser gate. Called by browser_r26.py; requires Node 22+.
const fs = require('node:fs');
const [wsUrl, screenshotPath, widthText, motion] = process.argv.slice(2);
const width = Number(widthText);

async function main() {
  const ws = new WebSocket(wsUrl);
  const pending = new Map();
  const errors = [];
  let nextId = 1;
  ws.onmessage = event => {
    const message = JSON.parse(event.data);
    if (message.id && pending.has(message.id)) {
      pending.get(message.id)(message);
      pending.delete(message.id);
    }
    if (message.method === 'Runtime.exceptionThrown') errors.push(message.params.exceptionDetails.text);
    if (message.method === 'Runtime.consoleAPICalled' && message.params.type === 'error')
      errors.push(message.params.args.map(arg => arg.value || arg.description).join(' '));
  };
  await new Promise((resolve,reject) => {ws.onopen=resolve;ws.onerror=reject;});
  async function command(method, params={}) {
    const id=nextId++;
    const response=new Promise(resolve=>pending.set(id,resolve));
    ws.send(JSON.stringify({id,method,params}));
    const result=await response;
    if (result.error) throw Error(JSON.stringify(result.error));
    return result.result;
  }
  async function evaluate(expression) {
    const result=await command('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});
    if (result.exceptionDetails) throw Error(result.exceptionDetails.text);
    return result.result.value;
  }
  async function wait(expression,timeoutMs=30000) {
    const deadline=Date.now()+timeoutMs;
    while(Date.now()<deadline) {
      if(await evaluate(expression)) return;
      await new Promise(resolve=>setTimeout(resolve,200));
    }
    throw Error('Timed out waiting for '+expression);
  }
  await command('Runtime.enable');
  await command('Page.enable');
  await command('Emulation.setDeviceMetricsOverride',{width,height:800,deviceScaleFactor:1,mobile:width<600});
  if (motion === 'reduce') await command('Emulation.setEmulatedMedia',
    {features:[{name:'prefers-reduced-motion',value:'reduce'}]});
  const started=Date.now();
  await wait("document.readyState==='complete' && !!window.box3d && !!document.getElementById('preset')");
  const closed=await evaluate("document.getElementById('truth').hidden && !document.querySelector('#box3d canvas')");
  if (!closed) throw Error('Truth view appeared before reveal');
  const cycles=[];
  for (let run=0;run<3;run++) {
    const cycleStarted=Date.now();
    if (run) {
      await evaluate("document.getElementById('again').click()");
      await wait("!document.getElementById('builder').hidden && document.querySelector('main').hidden");
    }
    await evaluate("document.getElementById('preset').click()");
    await evaluate("document.getElementById('seal').click()");
    await wait("!document.querySelector('main').hidden && document.getElementById('truth').hidden",60000);
    const sealed=await evaluate("fetch('/trace').then(r=>r.json()).then(t=>({revision:t.meta.revision,steps:t.steps.length,hasTruth:['peg','wall','friction','slot'].some(word=>JSON.stringify(t).includes(word))}))");
    if (sealed.hasTruth) throw Error('Sealed trace exposed board features');
    for (let i=0;i<sealed.steps;i++) await evaluate("document.getElementById('next').click()");
    await wait("!document.getElementById('challenge').hidden && !!document.getElementById('open').onclick");
    await evaluate("document.getElementById('open').click()");
    await wait("!document.getElementById('truth').hidden && !!document.querySelector('#box3d canvas')");
    await wait(motion === 'reduce' ? "!!window.__box3dMetrics?.reducedMotion" :
      "!!window.__box3dMetrics?.fps",10000);
    const metrics=await evaluate('window.__box3dMetrics');
    const reveal=await evaluate("({title:document.getElementById('title').textContent,actual:document.getElementById('actual').children.length,inferred:document.getElementById('inferred').children.length,canvas:!!document.querySelector('#box3d canvas'),viewport:innerWidth,scrollWidth:document.documentElement.scrollWidth})");
    const uncertainPeg=await evaluate("(()=>{const grid=document.getElementById('inferred');const peg=grid.querySelector('[data-kind=peg]');if(!peg)return null;const was=peg.classList.contains('uncertain');peg.classList.add('uncertain');const style=getComputedStyle(peg);const result={background:style.backgroundColor,stripes:style.backgroundImage,outline:style.outlineStyle};if(!was)peg.classList.remove('uncertain');return result})()");
    if (!uncertainPeg || !uncertainPeg.stripes.includes('rgba(6, 33, 27, 0.55)') || uncertainPeg.outline!=='dashed')
      throw Error('Unresolved peg does not show contrasting stripes: '+JSON.stringify(uncertainPeg));
    const elapsedMs=Date.now()-cycleStarted;
    if (!metrics.available || !reveal.canvas || reveal.title !== 'Box opened' ||
        reveal.actual !== reveal.inferred || reveal.scrollWidth > reveal.viewport || elapsedMs>90000)
      throw Error('Reveal or demo-duration acceptance failed');
    if (motion === 'normal' && metrics.fps<30) throw Error('3D animation below 30 fps');
    if (motion === 'reduce' && (!metrics.reducedMotion || metrics.frames!==1))
      throw Error('Reduced motion did not jump to the open lid');
    cycles.push({sealed,metrics,reveal,elapsedMs});
  }
  if (errors.length) throw Error('Browser console errors: '+errors.join('; '));
  if (screenshotPath) {
    const screenshot=await command('Page.captureScreenshot',{format:'png',captureBeyondViewport:true});
    fs.writeFileSync(screenshotPath,Buffer.from(screenshot.data,'base64'));
  }
  console.log(JSON.stringify({closed,cycles,elapsedMs:Date.now()-started,errors}));
  ws.close();
}
main().catch(error => {console.error(error);process.exitCode=1;});
