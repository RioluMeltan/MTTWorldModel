// Manual R-27 slide gate, launched by browser_r26.py --script browser_r27.cjs.
const fs = require('node:fs');
const [wsUrl, screenshotPath, widthText] = process.argv.slice(2);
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
  const started=Date.now();
  await wait("document.readyState==='complete' && !!window.box3d && !!document.getElementById('preset')");
  await evaluate("document.getElementById('preset').click()");
  await evaluate("document.getElementById('seal').click()");
  await wait("!document.querySelector('main').hidden && document.getElementById('truth').hidden",60000);
  const sealed=await evaluate("fetch('/trace').then(r=>r.json()).then(t=>({revision:t.meta.revision,steps:t.steps.length,hasTruth:['peg','wall','friction','slot'].some(word=>JSON.stringify(t).includes(word))}))");
  if (sealed.hasTruth) throw Error('Sealed trace exposed the board');
  for (let i=0;i<sealed.steps;i++) await evaluate("document.getElementById('next').click()");
  await wait("!document.getElementById('challenge').hidden && !!document.getElementById('open').onclick");
  await evaluate("document.getElementById('open').click()");
  await wait("!document.getElementById('truth').hidden && !!document.getElementById('show-anchor').onclick");
  const sourceMetric=await evaluate(`fetch('/reveal?expected=${sealed.revision}').then(r=>r.json()).then(t=>t.meta.results.find(row=>row[0]==='eig')[1])`);
  await evaluate("document.getElementById('show-anchor').click()");
  await wait("!document.getElementById('anchor').hidden && document.getElementById('truth').hidden");
  const slide=await evaluate("({title:document.getElementById('title').textContent,eyebrow:document.querySelector('#anchor .eyebrow').textContent,metric:document.getElementById('anchor-probes').textContent,costs:['cost-visual','cost-vacuum','cost-mechanical'].map(id=>document.getElementById(id).textContent),source:document.querySelector('#anchor a').textContent,href:document.querySelector('#anchor a').href,locator:document.querySelector('#anchor small a').parentElement.textContent,disclaimer:document.getElementById('anchor-result').textContent,headerMark:getComputedStyle(document.querySelector('header strong'),'::before').content,decisionMark:getComputedStyle(document.querySelector('#anchor p strong'),'::before').content,viewport:innerWidth,scrollWidth:document.documentElement.scrollWidth})");
  if (slide.title!=='The real-world analogue' || slide.eyebrow!=='Analogue / synthetic' ||
      slide.metric!==sourceMetric || slide.costs.join('|')!=='$40.50|$371.81|$1,490.00' ||
      slide.source!=='Source [K11]' || !slide.href.includes('epa.gov/') ||
      !slide.locator.includes('printed p. 427; PDF p. 428') ||
      !slide.disclaimer.includes('true observational equivalence class') ||
      !slide.disclaimer.includes('not field accuracy') ||
      !slide.headerMark.includes('◩') || slide.decisionMark.includes('◩') ||
      slide.scrollWidth>slide.viewport)
    throw Error('R-27 slide acceptance failed: '+JSON.stringify(slide));
  if (screenshotPath) {
    const screenshot=await command('Page.captureScreenshot',{format:'png',captureBeyondViewport:true});
    fs.writeFileSync(screenshotPath,Buffer.from(screenshot.data,'base64'));
  }
  await evaluate("document.getElementById('anchor-back').click()");
  const returned=await evaluate("!document.getElementById('truth').hidden && document.getElementById('anchor').hidden");
  if (!returned || errors.length) throw Error('Return navigation or console failed: '+errors.join('; '));
  console.log(JSON.stringify({sealed,slide,sourceMetric,returned,elapsedMs:Date.now()-started,errors}));
  ws.close();
}
main().catch(error => {console.error(error);process.exitCode=1;});
