// Offline contract tests. No requests or messages are sent.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const {minimumDate,dateError,fileError,sourceMessage} = require('../assets/showroom-visit.js');
const now = new Date('2026-12-10T18:00:00Z');
assert.equal(minimumDate(new Date('2026-12-11T05:59:59Z')), '2026-12-13');
assert.equal(minimumDate(new Date('2026-12-11T06:00:00Z')), '2026-12-14');
assert.equal(minimumDate(new Date('2026-03-08T07:30:00Z')), '2026-03-11');
assert.match(dateError('2026-12-12',now), /three days/);
assert.match(dateError('2026-12-13',now), /Sundays/);
assert.equal(dateError('2026-12-14',now), '');
assert.match(dateError('2027-02-30',now), /valid date/);
assert.equal(fileError({name:'fire.HEIC',size:10485760}), '');
assert.match(fileError({name:'fire.jpg',size:10485761}), /10 MB/);
assert.match(fileError({name:'file.html',size:10}), /photo/);
assert.ok(sourceMessage('Customer notes').startsWith('SOURCE: HEATCRAFTER'));
assert.ok(sourceMessage('x'.repeat(1700)).length < 2000);

function setup(response, valid=true, search='?model=enviro-ex35') {
  const events = {};
  const field = () => ({value:'',files:[],setCustomValidity(v){this.error=v;},addEventListener(){}});
  const elements = {'visit-date':field(),'fireplace-photo':field(),'your-email':field(),
    'visit-interest':field(),'visit-model':field(),'visit-time':field()};
  const option = {value:'enviro-ex35',textContent:'Enviro EX35 Gas Fireplace Insert',dataset:{interest:'Gas inserts'}};
  Object.assign(elements['visit-model'],{options:[option],selectedOptions:[option]});
  elements['visit-date'].value='2030-01-01';
  elements['visit-time'].value='9:00–10:00 a.m.';
  const button = {disabled:true}, status = {dataset:{},focus(){}};
  let calls=0,posted,resolve;
  const form = {elements,dataset:{endpoint:'mock-only'},querySelector:()=>button,reportValidity:()=>valid,
    addEventListener:(name,fn)=>events[name]=fn};
  const context = {document:{getElementById:id=>id==='visit-status'?status:form},window:{location:{search},addEventListener(){}},URLSearchParams,
    Intl,Date,AbortController,setInterval(){},setTimeout(){},clearTimeout(){},
    FormData:class {constructor(){this.values=new Map([['your-message','Customer notes']]);}get(k){return this.values.get(k);}set(k,v){this.values.set(k,v);}delete(k){this.values.delete(k);}},
    fetch:async (url,options)=>{calls++;posted=options; if(response==='network') throw new Error('Network failure');
      if(response==='pending') return new Promise(r=>resolve=r);
      return {ok:true,json:async()=>response};}};
  vm.runInNewContext(fs.readFileSync(require.resolve('../assets/showroom-visit.js'),'utf8'),context);
  return {submit:()=>events.submit({preventDefault(){}}),button,status,elements,
    calls:()=>calls,posted:()=>posted,resolve:()=>resolve({ok:true,json:async()=>({status:'mail_sent'})})};
}
(async()=>{
  let t=setup({status:'mail_sent'});
  assert.equal(t.button.disabled,false);
  await t.submit();await t.submit();
  assert.equal(t.calls(),1);assert.equal(t.button.disabled,true);
  assert.match(t.status.textContent,/not confirmed/);
  assert.match(t.posted().body.get('your-message'),/^SOURCE: HEATCRAFTER/);
  assert.match(t.posted().body.get('your-message'), /Requested model: Enviro EX35 Gas Fireplace Insert/);
  assert.match(t.posted().body.get('your-message'), /Interested in: Gas inserts/);
  assert.equal(t.posted().body.get('visit-interest'), '');
  assert.match(t.status.textContent, /2030.*Central.*EX35/);
  assert.equal(t.posted().credentials,'omit');
  t=setup({status:'mail_sent'},true,'?model=unlisted');
  assert.equal(t.elements['visit-model'].value,'');
  t.elements['visit-interest'].value='Gas log sets';
  await t.submit();
  assert.doesNotMatch(t.posted().body.get('your-message'), /Requested model:/);
  assert.match(t.posted().body.get('your-message'), /Interested in: Gas log sets/);
  t=setup({status:'validation_failed',invalid_fields:[{field:'your-email',message:'Invalid email'}]});
  await t.submit();assert.equal(t.elements['your-email'].error,'Invalid email');assert.equal(t.button.disabled,false);
  for (const response of [{status:'mail_failed'},{status:'spam'},'network']) {
    t=setup(response);await t.submit();assert.equal(t.status.dataset.state,'error');
    assert.equal(t.button.disabled,false);assert.equal(t.calls(),1);
  }
  t=setup({status:'mail_sent'},false);await t.submit();assert.equal(t.calls(),0);
  t=setup('pending');const pending=t.submit();await t.submit();assert.equal(t.calls(),1);t.resolve();await pending;
  console.log('Showroom checks passed: dates, uploads, source attribution, validation, delivery states, duplicate prevention. No email sent.');
})().catch(error=>{console.error(error);process.exitCode=1;});
