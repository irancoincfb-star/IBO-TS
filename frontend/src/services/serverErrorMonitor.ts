/**
 * Global server-error monitor.
 *
 * Every service module in this app calls the browser `fetch` directly
 * (AuthService, PricingService, SignalsDesk, etc.) — there is no single
 * shared API client to hook into. Rather than touching each of those call
 * sites, this module wraps `window.fetch` exactly once at app startup and
 * watches every same-origin `/api/` response. Any 5xx dispatches a
 * `ibots:server-error` CustomEvent that App.tsx listens for to render
 * ServerErrorPage. A later 2xx/3xx/4xx `/api/` response (e.g. a manual
 * retry) dispatches `ibots:server-recovered` to clear it.
 *
 * This intentionally does not touch individual fetch call sites: it is a
 * single, isolated, idempotent install that cannot change request/response
 * behavior (it only observes and re-returns the original Response).
 */

let installed = false;

export function installServerErrorMonitor(): void {
  if (installed || typeof window === 'undefined' || !window.fetch) return;
  installed = true;

  const originalFetch = window.fetch.bind(window);

  window.fetch = async (input: RequestInfo | URL, init?: RequestInit): Promise<Response> => {
    const response = await originalFetch(input, init);

    try {
      const url = typeof input === 'string' ? input : input instanceof URL ? input.toString() : input.url;
      const isApiCall = url.includes('/api/');

      if (isApiCall) {
        if (response.status >= 500) {
          window.dispatchEvent(
            new CustomEvent('ibots:server-error', {
              detail: { url, status: response.status },
            })
          );
        } else {
          window.dispatchEvent(new CustomEvent('ibots:server-recovered'));
        }
      }
    } catch {
      // Never let monitoring break the real request/response.
    }

    return response;
  };
}
