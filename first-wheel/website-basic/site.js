// WhatsApp number: country code, digits only
const PHONE='971585734341';
document.querySelectorAll('[data-wa]').forEach(a=>{a.href='https://wa.me/'+PHONE+'?text='+encodeURIComponent(a.dataset.wa);a.target='_blank';a.rel='noopener'});
