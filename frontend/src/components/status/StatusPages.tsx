import React, { useEffect, useState } from 'react';

/**
 * Shared pearl-theme (white + barely-there iridescent gradient) backdrop used
 * by every standalone status page (loading, 404, 500, offline, generic error).
 * Never dark. Respects prefers-reduced-motion by disabling the slow hue drift.
 */
const PearlBackdrop: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <div
    className="min-h-screen w-full flex items-center justify-center px-6 text-slate-900 pearl-bg"
    style={{
      background:
        'radial-gradient(circle at 20% 20%, rgba(251,232,237,0.55), transparent 55%),' +
        'radial-gradient(circle at 80% 15%, rgba(224,236,249,0.55), transparent 50%),' +
        'radial-gradient(circle at 50% 85%, rgba(243,231,247,0.5), transparent 55%),' +
        '#ffffff',
      backgroundSize: '200% 200%',
    }}
  >
    <style>{`
      @keyframes pearlDrift { 0% { background-position: 0% 50%; } 50% { background-position: 100% 50%; } 100% { background-position: 0% 50%; } }
      @media (prefers-reduced-motion: no-preference) {
        .pearl-bg { animation: pearlDrift 22s ease-in-out infinite; }
      }
    `}</style>
    <div className="w-full max-w-sm text-center space-y-5">{children}</div>
  </div>
);

const Mark: React.FC = () => (
  <img
    src="/assets/ibots_logo_transparent.png"
    alt="IBOTS"
    className="h-14 w-14 mx-auto drop-shadow-sm"
  />
);

const Title: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <h1 className="text-lg font-black text-slate-900">{children}</h1>
);

const Body: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <p className="text-xs font-semibold text-slate-500 leading-relaxed">{children}</p>
);

const PrimaryButton: React.FC<{ onClick: () => void; children: React.ReactNode }> = ({ onClick, children }) => (
  <button
    onClick={onClick}
    className="inline-flex items-center gap-2 rounded-2xl bg-gradient-to-r from-brand-600 to-brand-600 hover:from-brand-500 hover:to-brand-500 px-6 py-2.5 text-xs font-black text-white shadow-md shadow-brand-500/20 transition-all cursor-pointer"
  >
    {children}
  </button>
);

export type Locale = 'fa' | 'en';
/** Alias kept for components/common/ErrorBoundary.tsx, which already expected this name. */
export type StatusLocale = Locale;

export const useOnlineStatus = (): boolean => {
  const [online, setOnline] = useState(typeof navigator !== 'undefined' ? navigator.onLine : true);
  useEffect(() => {
    const on = () => setOnline(true);
    const off = () => setOnline(false);
    window.addEventListener('online', on);
    window.addEventListener('offline', off);
    return () => {
      window.removeEventListener('online', on);
      window.removeEventListener('offline', off);
    };
  }, []);
  return online;
};

export const LoadingPage: React.FC<{ locale: Locale }> = ({ locale }) => (
  <PearlBackdrop>
    <div className="animate-spin h-10 w-10 mx-auto rounded-full border-2 border-brand-200 border-t-brand-600" />
    <Title>{locale === 'fa' ? 'در حال بارگذاری…' : 'Loading…'}</Title>
  </PearlBackdrop>
);

export const NotFoundPage: React.FC<{ locale: Locale; onBackToDashboard: () => void }> = ({ locale, onBackToDashboard }) => (
  <PearlBackdrop>
    <Mark />
    <Title>{locale === 'fa' ? 'صفحه مورد نظر یافت نشد' : 'Page not found'}</Title>
    <Body>
      {locale === 'fa'
        ? 'آدرسی که وارد کرده‌اید در IBO-TS وجود ندارد یا جابه‌جا شده است.'
        : "The page you're looking for doesn't exist or has moved."}
    </Body>
    <PrimaryButton onClick={onBackToDashboard}>
      {locale === 'fa' ? 'بازگشت به داشبورد' : 'Back to dashboard'}
    </PrimaryButton>
  </PearlBackdrop>
);

export const ServerErrorPage: React.FC<{ locale: Locale; onRetry: () => void }> = ({ locale, onRetry }) => (
  <PearlBackdrop>
    <Mark />
    <Title>{locale === 'fa' ? 'خطایی در سرور رخ داد' : 'Something went wrong'}</Title>
    <Body>
      {locale === 'fa'
        ? 'سرویس IBO-TS موقتاً در دسترس نیست. تیم فنی در حال بررسی است.'
        : "IBO-TS is temporarily unavailable. Our team has been notified."}
    </Body>
    <PrimaryButton onClick={onRetry}>{locale === 'fa' ? 'تلاش دوباره' : 'Try again'}</PrimaryButton>
  </PearlBackdrop>
);

/**
 * Alias kept for components/common/ErrorBoundary.tsx (pre-existing consumer in
 * this codebase, written before this file was last repaired). Same visual as
 * ServerErrorPage; `fullScreen` is accepted and ignored since PearlBackdrop is
 * always full-screen already.
 */
export const ErrorPage: React.FC<{ locale: Locale; onRetry: () => void; fullScreen?: boolean }> = ({ locale, onRetry }) => (
  <ServerErrorPage locale={locale} onRetry={onRetry} />
);

export const OfflinePage: React.FC<{ locale: Locale }> = ({ locale }) => {
  const online = useOnlineStatus();
  useEffect(() => {
    if (online) window.location.reload();
  }, [online]);
  return (
    <PearlBackdrop>
      <Mark />
      <Title>{locale === 'fa' ? 'اتصال اینترنت قطع است' : "You're offline"}</Title>
      <Body>
        {locale === 'fa'
          ? 'اتصال خود را بررسی کنید؛ به‌محض اتصال مجدد، صفحه خودکار بازخوانی می‌شود.'
          : "Check your connection — we'll reconnect automatically."}
      </Body>
    </PearlBackdrop>
  );
};

export const GenericErrorPage: React.FC<{ locale: Locale; onReset: () => void }> = ({ locale, onReset }) => (
  <PearlBackdrop>
    <Mark />
    <Title>{locale === 'fa' ? 'یک خطای غیرمنتظره رخ داد' : 'An unexpected error occurred'}</Title>
    <PrimaryButton onClick={onReset}>{locale === 'fa' ? 'بازگشت' : 'Go back'}</PrimaryButton>
  </PearlBackdrop>
);

export class AppErrorBoundary extends React.Component<
  { locale: Locale; children: React.ReactNode },
  { hasError: boolean }
> {
  constructor(props: { locale: Locale; children: React.ReactNode }) {
    super(props);
    this.state = { hasError: false };
  }
  static getDerivedStateFromError() {
    return { hasError: true };
  }
  componentDidCatch(error: unknown) {
    // eslint-disable-next-line no-console
    console.error('[AppErrorBoundary]', error);
  }
  render() {
    if (this.state.hasError) {
      return (
        <GenericErrorPage
          locale={this.props.locale}
          onReset={() => {
            this.setState({ hasError: false });
            window.location.href = '/';
          }}
        />
      );
    }
    return this.props.children;
  }
}
