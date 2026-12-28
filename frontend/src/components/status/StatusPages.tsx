import React, { useEffect, useState } from 'react';
import { AlertTriangle, Lock, ShieldCheck } from '../common/TailwindIcons';

export type StatusLocale = 'en' | 'fa';

// Pearl theme: always light. White base with a very faint pearl gradient. Never dark.
const pearlStyle: React.CSSProperties = {
  background:
    'radial-gradient(ellipse at top, #f8fafc 0%, #ffffff 60%), linear-gradient(135deg, #ffffff 0%, #f8fafc 55%, #f1f5f9 100%)',
};

interface ShellProps {
  locale: StatusLocale;
  icon?: React.ReactNode;
  code?: string;
  title: string;
  message: string;
  actions?: React.ReactNode;
  fullScreen?: boolean;
}

export const PearlStatusPage: React.FC<ShellProps> = ({ locale, icon, code, title, message, actions, fullScreen }) => (
  <div
    dir={locale === 'fa' ? 'rtl' : 'ltr'}
    lang={locale}
    className={`${fullScreen ? 'min-h-screen' : 'min-h-[60vh]'} w-full flex items-center justify-center p-6 font-sans text-slate-900`}
    style={pearlStyle}
  >
    <div className="w-full max-w-md rounded-3xl border border-slate-200/80 bg-white/85 p-8 text-center shadow-sm space-y-4">
      {code && <div className="text-[11px] font-black tracking-widest text-slate-400">{code}</div>}
      {icon && (
        <div className="mx-auto flex h-14 w-14 items-center justify-center rounded-2xl border border-slate-200 bg-white shadow-sm">
          {icon}
        </div>
      )}
      <h2 className="text-lg font-black text-slate-900">{title}</h2>
      <p className="text-xs font-semibold leading-relaxed text-slate-600">{message}</p>
      {actions && <div className="flex flex-wrap items-center justify-center gap-2 pt-2">{actions}</div>}
    </div>
  </div>
);

const ActionButton: React.FC<{ onClick: () => void; children: React.ReactNode }> = ({ onClick, children }) => (
  <button
    type="button"
    onClick={onClick}
    className="cursor-pointer rounded-xl bg-brand-600 px-5 py-2.5 text-xs font-bold text-white shadow-sm transition-all hover:bg-brand-500"
  >
    {children}
  </button>
);

export const LoadingPage: React.FC<{ locale: StatusLocale }> = ({ locale }) => (
  <div
    dir={locale === 'fa' ? 'rtl' : 'ltr'}
    lang={locale}
    className="min-h-[60vh] w-full flex items-center justify-center p-6 font-sans"
    style={pearlStyle}
    role="status"
    aria-live="polite"
  >
    <div className="w-full max-w-md space-y-3">
      <div className="h-4 w-2/3 mx-auto animate-pulse rounded-full bg-slate-200/80" />
      <div className="h-24 w-full animate-pulse rounded-3xl bg-slate-100/90" />
      <div className="h-4 w-1/2 mx-auto animate-pulse rounded-full bg-slate-200/80" />
      <p className="pt-2 text-center text-[11px] font-semibold text-slate-500">
        {locale === 'fa' ? 'در حال بارگذاری…' : 'Loading…'}
      </p>
    </div>
  </div>
);

export const ErrorPage: React.FC<{ locale: StatusLocale; onRetry?: () => void; fullScreen?: boolean }> = ({ locale, onRetry, fullScreen }) => (
  <PearlStatusPage
    locale={locale}
    fullScreen={fullScreen}
    icon={<AlertTriangle className="h-7 w-7 text-rose-500" />}
    title={locale === 'fa' ? 'خطا در بارگذاری بخش‌هایی از برنامه' : 'Application Loading Error'}
    message={
      locale === 'fa'
        ? 'IBO-TS با مشکل موقت در پردازش مواجه شد. لطفاً یک‌بار صفحه را تازه‌سازی کنید.'
        : 'IBO-TS encountered a temporary rendering issue. Please reload the page.'
    }
    actions={
      onRetry ? <ActionButton onClick={onRetry}>{locale === 'fa' ? 'بارگذاری مجدد صفحه' : 'Reload Page'}</ActionButton> : undefined
    }
  />
);

export const ServerErrorPage: React.FC<{ locale: StatusLocale; onRetry?: () => void }> = ({ locale, onRetry }) => (
  <PearlStatusPage
    locale={locale}
    code="500"
    icon={<AlertTriangle className="h-7 w-7 text-rose-500" />}
    title={locale === 'fa' ? 'خطای داخلی سرور' : 'Internal Server Error'}
    message={
      locale === 'fa'
        ? 'در حال حاضر سرور پاسخگو نیست. چند لحظه بعد دوباره تلاش کنید.'
        : 'The server could not complete your request. Please try again in a moment.'
    }
    actions={
      onRetry ? <ActionButton onClick={onRetry}>{locale === 'fa' ? 'تلاش مجدد' : 'Retry'}</ActionButton> : undefined
    }
  />
);

export const NotFoundPage: React.FC<{ locale: StatusLocale; onGoHome: () => void }> = ({ locale, onGoHome }) => (
  <PearlStatusPage
    locale={locale}
    code="404"
    icon={<Lock className="h-7 w-7 text-slate-500" />}
    title={locale === 'fa' ? 'صفحه مورد نظر یافت نشد' : 'Page Not Found'}
    message={
      locale === 'fa' ? 'آدرس واردشده در سامانه وجود ندارد.' : 'The requested page does not exist.'
    }
    actions={<ActionButton onClick={onGoHome}>{locale === 'fa' ? 'بازگشت به داشبورد' : 'Back to Dashboard'}</ActionButton>}
  />
);

export const OfflinePage: React.FC<{ locale: StatusLocale }> = ({ locale }) => (
  <div className="fixed inset-0 z-[100]" role="alert">
    <PearlStatusPage
      locale={locale}
      fullScreen
      icon={<ShieldCheck className="h-7 w-7 text-slate-500" />}
      title={locale === 'fa' ? 'اتصال اینترنت قطع است' : 'You are offline'}
      message={
        locale === 'fa'
          ? 'به محض برقراری مجدد اتصال، برنامه به‌صورت خودکار ادامه می‌یابد.'
          : 'The app will resume automatically once your connection is back.'
      }
    />
  </div>
);

export function useOnlineStatus(): boolean {
  const [online, setOnline] = useState<boolean>(() =>
    typeof navigator === 'undefined' ? true : navigator.onLine !== false
  );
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
}

