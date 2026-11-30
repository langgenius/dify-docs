(() => {
  if (window.location.hostname !== 'docs.dify.ai') return;

  const measurementId = 'G-B5TG2FWMEJ';
  const disableKey = `ga-disable-${measurementId}`;
  const scriptId = 'docs-ga4';

  function hasAnalyticsConsent() {
    const consent = document.cookie.match(/(?:^|;\s*)cookieyes-consent=([^;]+)/);
    if (!consent) return false;

    try {
      return decodeURIComponent(consent[1]).split(',').includes('analytics:yes');
    } catch {
      return false;
    }
  }

  function syncAnalyticsConsent() {
    const allowed = hasAnalyticsConsent();
    window[disableKey] = !allowed;
    if (!allowed || document.getElementById(scriptId)) return;

    const dataLayer = window.dataLayer = window.dataLayer || [];
    function gtag() {
      dataLayer.push(arguments);
    }

    const script = document.createElement('script');
    script.id = scriptId;
    script.async = true;
    script.src = `https://www.googletagmanager.com/gtag/js?id=${measurementId}`;
    script.addEventListener('load', () => {
      if (!hasAnalyticsConsent()) {
        script.remove();
        return;
      }
      gtag('js', new Date());
      gtag('config', measurementId);
    }, { once: true });
    script.addEventListener('error', () => script.remove(), { once: true });
    document.head.appendChild(script);
  }

  window[disableKey] = true;
  document.addEventListener('cookieyes_consent_update', syncAnalyticsConsent);

  const existingBanner = document.getElementById('cookieyes');
  if (existingBanner) {
    existingBanner.addEventListener('load', syncAnalyticsConsent, { once: true });
    syncAnalyticsConsent();
    return;
  }

  const banner = document.createElement('script');
  banner.id = 'cookieyes';
  banner.src = 'https://cdn-cookieyes.com/client_data/2a645945fcae53f8e025a2b1/script.js';
  banner.addEventListener('load', syncAnalyticsConsent, { once: true });
  document.head.appendChild(banner);
})();
