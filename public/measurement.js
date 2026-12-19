(() => {
  const id = 'G-QF5BVD1ETH';
  const pref = 'kbc.measurement.1';
  const allowed = ['/', '/schools/', '/roblox-parental-controls/', '/youtube-shorts/', '/ai-chatbots/', '/minecraft-fortnite/'];
  if (location.hostname !== 'kidsbeforeclicks.au' || !allowed.includes(location.pathname)) return;
  const form = document.querySelector('#measurement');
  if (!form) return;
  let choice;
  try { choice = localStorage.getItem(pref); } catch { return; }
  const status = form.querySelector('output');
  const privateMode = navigator.globalPrivacyControl || navigator.doNotTrack === '1';
  const enable = form.querySelector('[value=yes]');
  const disable = form.querySelector('[value=no]');
  form.hidden = false;
  enable.disabled = !!privateMode;
  const active = choice === 'yes' && !privateMode;
  status.textContent = privateMode ? 'Off by browser request.' : active ? 'On.' : 'Off.';
  enable.hidden = active;
  disable.textContent = active ? "Turn analytics off" : "Keep analytics off";
  disable.hidden = !active && (choice === 'no' || !!privateMode);
  const focusKey = pref + '.focus';
  try {
    const returnTo = sessionStorage.getItem(focusKey);
    sessionStorage.removeItem(focusKey);
    if (returnTo === location.pathname) (active ? disable : enable).focus();
  } catch { /* Storage may be unavailable. */ }
  form.addEventListener('click', event => {
    const button = event.target;
    if (button !== enable && button !== disable) return;
    const yes = button === enable && !privateMode;
    if (!yes) {
      window['ga-disable-' + id] = true;
      for (const cookie of document.cookie.split(';')) {
        const name = cookie.split('=')[0].trim();
        if (name === '_ga' || name.startsWith('_ga_')) {
          for (const suffix of ['', '; Domain=kidsbeforeclicks.au']) {
            document.cookie = name + '=; Max-Age=0; Path=/' + suffix;
          }
        }
      }
    }
    try { localStorage.setItem(pref, yes ? 'yes' : 'no'); }
    catch { status.textContent = 'Your browser could not save this choice.'; return; }
    try { sessionStorage.setItem(focusKey, location.pathname); } catch {}
    location.reload();
  });
  if (!active) return;
  window.dataLayer = window.dataLayer || [];
  function gtag(){ window.dataLayer.push(arguments); }
  gtag('consent', 'default', {ad_storage:'denied', ad_user_data:'denied',
    ad_personalization:'denied', analytics_storage:'granted'});
  gtag('js', new Date());
  gtag('config', id, {allow_google_signals:false, allow_ad_personalization_signals:false,
    page_location:location.origin + location.pathname, page_referrer:'',
    cookie_expires:2592000, cookie_update:false});
  const script = document.createElement('script');
  script.async = true;
  script.src = 'https://www.googletagmanager.com/gtag/js?id=' + id;
  document.head.appendChild(script);
})();
