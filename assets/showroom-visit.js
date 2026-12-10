/* HeatCrafter requests use the existing Chimney Monkey display-room form. */
(function () {
  'use strict';
  const SOURCE = 'SOURCE: HEATCRAFTER — heatcrafter.com showroom visit request\nReply to the customer below on behalf of HEATCRAFTER.\n\n';
  function minimumDate(now = new Date()) {
    const parts = Object.fromEntries(new Intl.DateTimeFormat('en-US', {timeZone:'America/Chicago',year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(now).map(x => [x.type,x.value]));
    return new Date(Date.UTC(+parts.year,+parts.month-1,+parts.day+3)).toISOString().slice(0,10);
  }
  function dateError(value, now = new Date()) {
    if (!value) return '';
    if (!/^\d{4}-\d{2}-\d{2}$/.test(value)) return 'Please choose a valid date.';
    const d = new Date(value+'T12:00:00Z');
    if (!Number.isFinite(d.getTime()) || d.toISOString().slice(0,10) !== value) return 'Please choose a valid date.';
    if (value < minimumDate(now)) return 'Please choose a date at least three days from today.';
    return d.getUTCDay()===0 ? 'Sundays are unavailable. Please choose Monday through Saturday.' : '';
  }
  function fileError(file) {
    if (!file || !file.name) return '';
    if (!/\.(jpe?g|png|webp|heic|heif)$/i.test(file.name)) return 'Please choose a JPG, PNG, WebP or HEIC photo.';
    return file.size > 10485760 ? 'Please choose a photo smaller than 10 MB.' : '';
  }
  function sourceMessage(message) { return SOURCE + (message || 'No additional customer notes.'); }
  if (typeof module !== 'undefined' && module.exports) module.exports = {minimumDate,dateError,fileError,sourceMessage};
  if (typeof document === 'undefined') return;
  const form = document.getElementById('showroom-visit-form');
  if (!form) return;
  const date = form.elements['visit-date'], photo = form.elements['fireplace-photo'];
  const status = document.getElementById('visit-status'), button = form.querySelector('button[type="submit"]');
  let sending = false, sent = false;
  function validateDate() { date.min=minimumDate(); date.setCustomValidity(dateError(date.value)); }
  function validatePhoto() { photo.setCustomValidity(fileError(photo.files[0])); }
  function show(message,state) { status.textContent=message;status.dataset.state=state;status.focus(); }
  form.addEventListener('input', event => { if (event.target.setCustomValidity) event.target.setCustomValidity(''); if(event.target===date) validateDate(); if(event.target===photo) validatePhoto(); });
  date.addEventListener('change',validateDate);photo.addEventListener('change',validatePhoto);
  window.addEventListener('focus',validateDate);setInterval(validateDate,60000);validateDate();
  form.addEventListener('submit',async event => {
    event.preventDefault();
    if(sending||sent) return;
    validateDate();validatePhoto();
    if(!form.reportValidity()) return;
    const data=new FormData(form);data.set('your-message',sourceMessage(data.get('your-message')));
    sending=true;button.disabled=true;button.textContent='Sending your request…';status.textContent='';
    const controller=new AbortController(), timer=setTimeout(()=>controller.abort(),45000);
    try {
      const response=await fetch(form.dataset.endpoint,{method:'POST',body:data,credentials:'omit',signal:controller.signal});
      if(!response.ok) throw new Error('HTTP '+response.status);
      const result=await response.json();
      if(result.status==='mail_sent') {
        sent=true;button.textContent='Request sent';
        show('Your HEATCRAFTER visit request has been sent to our Chimney Monkey team. Your appointment is not confirmed yet; we’ll contact you to agree on the date and time.','success');
      } else if(result.status==='validation_failed') {
        for(const error of result.invalid_fields||[]) {
          const field=form.elements[error.field];
          if(field && field.setCustomValidity) field.setCustomValidity(error.message||'Please check this field.');
        }
        show('Please check the highlighted details and send your request again.','error');form.reportValidity();
      } else {
        show('Your request could not be sent. Please email Contact@chimneymonkey.com with “HEATCRAFTER showroom visit” in the subject.','error');
      }
    } catch(error) {
      show('We couldn’t confirm whether your request arrived. Please email Contact@chimneymonkey.com with “HEATCRAFTER showroom visit” in the subject before sending another request.','error');
    } finally {
      clearTimeout(timer);sending=false;
      if(!sent) {button.disabled=false;button.innerHTML='Request my showroom visit <span aria-hidden="true">→</span>';}
    }
  });
  button.disabled=false;
})();
