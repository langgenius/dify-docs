// Enable after the docs CookieYes category and withdrawal behavior are verified.
(() => {
  const enabled = false;
  const clientId = 'a45f345b0c0dbbe';
  if (!enabled || !clientId || window.location.hostname !== 'docs.dify.ai') return;

  const category = 'advertisement';
  const scriptId = 'reo-basic-beacon';

  function hasConsent() {
    const consent = document.cookie.match(/(?:^|;\s*)cookieyes-consent=([^;]+)/);
    if (!consent) return false;

    try {
      return decodeURIComponent(consent[1]).split(',').includes(`${category}:yes`);
    } catch {
      return false;
    }
  }

  function loadBeacon() {
    if (!hasConsent() || document.getElementById(scriptId)) return;

    const script = document.createElement('script');
    script.id = scriptId;
    script.src = `https://static.reo.dev/${clientId}/reo.js`;
    script.addEventListener('load', () => {
      if (hasConsent()) {
        window.Reo?.init({ clientID: clientId, dnt: ['form_capture'] });
      }
    }, { once: true });
    script.addEventListener('error', () => script.remove(), { once: true });
    document.head.appendChild(script);
  }

  document.addEventListener('cookieyes_consent_update', loadBeacon);
  loadBeacon();
})();
