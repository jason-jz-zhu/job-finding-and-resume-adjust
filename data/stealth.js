// Anti-detection patches for Playwright MCP
// Injected on every page load via --init-script

// 1. Remove navigator.webdriver flag
Object.defineProperty(navigator, 'webdriver', { get: () => undefined });

// 2. Mock window.chrome runtime (present in real Chrome, missing in automation)
if (!window.chrome) {
  window.chrome = { runtime: {}, loadTimes: function(){}, csi: function(){} };
}

// 3. Fix permissions API (automation mode returns inconsistent results)
const originalQuery = window.navigator.permissions.query;
window.navigator.permissions.query = (parameters) =>
  parameters.name === 'notifications'
    ? Promise.resolve({ state: Notification.permission })
    : originalQuery(parameters);

// 4. Spoof plugins (real Chrome has plugins, headless doesn't)
Object.defineProperty(navigator, 'plugins', {
  get: () => [
    { name: 'Chrome PDF Plugin', filename: 'internal-pdf-viewer' },
    { name: 'Chrome PDF Viewer', filename: 'mhjfbmdgcfjbbpaeojofohoefgiehjai' },
    { name: 'Native Client', filename: 'internal-nacl-plugin' },
  ],
});

// 5. Spoof languages (headless sometimes lacks this)
Object.defineProperty(navigator, 'languages', {
  get: () => ['en-US', 'en'],
});

// 6. Fix WebGL vendor (SwiftShader = headless indicator)
const getParameter = WebGLRenderingContext.prototype.getParameter;
WebGLRenderingContext.prototype.getParameter = function(parameter) {
  if (parameter === 37445) return 'Intel Inc.';           // UNMASKED_VENDOR_WEBGL
  if (parameter === 37446) return 'Intel Iris OpenGL Engine'; // UNMASKED_RENDERER_WEBGL
  return getParameter.call(this, parameter);
};

// 7. Remove automation-related properties from window
delete window.cdc_adoQpoasnfa76pfcZLmcfl_Array;
delete window.cdc_adoQpoasnfa76pfcZLmcfl_Promise;
delete window.cdc_adoQpoasnfa76pfcZLmcfl_Symbol;
