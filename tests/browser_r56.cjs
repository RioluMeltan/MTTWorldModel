// Manual mobile browser gate, launched by browser_r26.py --script browser_r56.cjs.
const fs = require('node:fs');
const [wsUrl, screenshotPath, widthText] = process.argv.slice(2);
const width = Number(widthText);
let activeSocket;

async function main() {
  const ws = activeSocket = new WebSocket(wsUrl);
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
    if(result.error) throw Error(JSON.stringify(result.error));
    return result.result;
  }
  async function evaluate(expression) {
    const result=await command('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});
    if(result.exceptionDetails) throw Error(result.exceptionDetails.text);
    return result.result.value;
  }
  async function wait(expression) {
    const deadline=Date.now()+30000;
    while(Date.now()<deadline) {
      if(await evaluate(expression)) return;
      await new Promise(resolve=>setTimeout(resolve,200));
    }
    throw Error('Timed out waiting for '+expression);
  }
  await command('Runtime.enable');
  await command('Page.enable');
  await command('Emulation.setDeviceMetricsOverride',{width,height:800,deviceScaleFactor:1,mobile:false});
  await wait("document.readyState==='complete' && !!document.getElementById('preset') && !!document.getElementById('seal')?.onclick && document.querySelectorAll('#grid button').length===12");
  await evaluate("document.getElementById('preset').click()");
  await evaluate("document.getElementById('seal').click()");
  await wait("document.getElementById('builder').hidden && !document.getElementById('session').hidden");
  const sealed=await evaluate("fetch('/phone/state').then(r=>r.json())");
  if(!sealed.sealed || !sealed.next_probe || sealed.truth ||
     ['world_index','features','slot','peg','wall','friction'].some(word=>JSON.stringify(sealed).includes(word)))
    throw Error('Projector response exposed the selected world before reveal');
  if(screenshotPath) {
    const screenshot=await command('Page.captureScreenshot',{format:'png',captureBeyondViewport:true});
    fs.writeFileSync(screenshotPath,Buffer.from(screenshot.data,'base64'));
  }
  await evaluate("document.getElementById('answer').click()");
  await wait("document.getElementById('sent').textContent.includes('Outcomes sent: 1')");
  const observed=await evaluate("fetch('/phone/state').then(r=>r.json())");
  if(observed.steps.length!==1 || observed.truth ||
     ['world_index','features','slot','peg','wall','friction'].some(word=>JSON.stringify(observed).includes(word)))
    throw Error('Projector response after a probe exposed the world');
  await evaluate("document.getElementById('reveal').click()");
  await wait("document.getElementById('heading').textContent==='Box revealed'");
  const revealed=await evaluate("fetch('/phone/state').then(r=>r.json())");
  if(revealed.next_probe!==null || !await evaluate("document.getElementById('next').textContent==='Box revealed. This session is complete.' && document.getElementById('answer').disabled"))
    throw Error('Revealed phone session still requests a launch');
  const layout=Object.fromEntries(revealed.truth.features.map(f=>[f.kind,f.slot]));
  const viewport=await evaluate("({width:innerWidth,scrollWidth:document.documentElement.scrollWidth})");
  if(layout.peg!==1 || layout.wall!==9 || layout.friction!==4 || viewport.width!==width || viewport.scrollWidth>viewport.width || errors.length)
    throw Error('Phone browser acceptance failed: '+JSON.stringify({layout,viewport,errors}));
  const projector=await evaluate("location.origin+'/projector'");
  await command('Page.navigate',{url:projector});
  await wait("document.getElementById('status')?.textContent.startsWith('Box revealed') && document.getElementById('truth') && !document.getElementById('truth').hidden");
  if(!await evaluate("document.getElementById('next').textContent===''") )
    throw Error('Revealed projector still requests a launch');
  await evaluate("fetch('/phone/seal',{method:'POST'}).then(r=>r.json())");
  await wait("document.getElementById('status')?.textContent.startsWith('Box sealed') && document.getElementById('truth').hidden && document.getElementById('next').textContent.startsWith('Next probe:')");
  console.log(JSON.stringify({sealedSteps:sealed.steps.length,observedSteps:observed.steps.length,layout,viewport,projectorReveal:true,projectorRestart:true,errors}));
  ws.close();
}
main().catch(error => {console.error(error);process.exitCode=1;}).finally(()=>activeSocket?.close());
