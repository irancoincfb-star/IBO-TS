import React, { useEffect, useRef, useState } from 'react';
import { useI18n } from '../../i18n';
import { LiveStatRow } from './LiveStatCard';
import { IBOTSCinema } from '../dashboard/IBOTSCinema';
import type { AppTab } from '../../App';

/**
 * Pearl-theme (white + barely-there iridescent gradient, never dark) scroll-driven
 * intro. Three scenes, scroll-snapped on desktop, plain stacked fade on mobile /
 * prefers-reduced-motion:
 *   1. Brand: logo assembles in, short tagline (EN on .com, FA/RTL on .ir)
 *   2. Live data: real count-up stats from LiveStatRow (same API as the Performance tab)
 *   3. Dashboard preview: the real IBOTSCinema charts, then a CTA into the app
 *
 * PWA/web: shown on every fresh visit to the root route.
 * Native APK shell: shown once after first install (caller passes `once` + persists
 * the "seen" flag — this component itself has no storage opinion).
 */

const PearlPage: React.FC<{ children: React.ReactNode; className?: string }> = ({ children, className = '' }) => (
  <section
    className={`min-h-screen w-full flex flex-col items-center justify-center px-6 py-16 text-center pearl-bg relative ${className}`}
    style={{
      background:
        'radial-gradient(circle at 15% 20%, rgba(251,232,237,0.5), transparent 55%),' +
        'radial-gradient(circle at 85% 15%, rgba(224,236,249,0.5), transparent 50%),' +
        'radial-gradient(circle at 50% 90%, rgba(243,231,247,0.45), transparent 55%),' +
        '#ffffff',
      backgroundSize: '200% 200%',
    }}
  >
    {children}
  </section>
);

const useRevealOnScroll = () => {
  const ref = useRef<HTMLDivElement>(null);
  const [revealed, setRevealed] = useState(false);
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const io = new IntersectionObserver(([e]) => e.isIntersecting && setRevealed(true), { threshold: 0.35 });
    io.observe(el);
    return () => io.disconnect();
  }, []);
  return [ref, revealed] as const;
};

interface LandingScrollStoryProps {
  onFinish: () => void;
  onNavigateTab: (tab: AppTab) => void;
}

export const LandingScrollStory: React.FC<LandingScrollStoryProps> = ({ onFinish, onNavigateTab }) => {
  const { locale } = useI18n();
  const isFa = locale !== 'en';
  const reducedMotion = typeof window !== 'undefined' && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const [scene1Ref, scene1In] = useRevealOnScroll();
  const [scene2Ref, scene2In] = useRevealOnScroll();
  const [scene3Ref, scene3In] = useRevealOnScroll();

  // IBOTSCinema's own prop type is (tab: string) => void (it's reused across
  // contexts that don't all know about AppTab); narrow here at the call site.
  const handleCinemaNavigate = (tab: string) => onNavigateTab(tab as AppTab);

  return (
    <div
      dir={isFa ? 'rtl' : 'ltr'}
      className="w-full overflow-y-auto"
      style={!reducedMotion ? { scrollSnapType: 'y proximity', height: '100vh' } : undefined}
    >
      <style>{`
        @keyframes pearlDrift { 0% { background-position: 0% 50%; } 50% { background-position: 100% 50%; } 100% { background-position: 0% 50%; } }
        @media (prefers-reduced-motion: no-preference) { .pearl-bg { animation: pearlDrift 24s ease-in-out infinite; } }
        @keyframes logoAssemble { from { opacity: 0; transform: scale(0.6) rotate(-120deg); } to { opacity: 1; transform: scale(1) rotate(0deg); } }
        @keyframes fadeUp { from { opacity: 0; transform: translateY(16px); } to { opacity: 1; transform: translateY(0); } }
      `}</style>

      {/* Scene 1: brand */}
      <div ref={scene1Ref} style={{ scrollSnapAlign: 'start' }}>
        <PearlPage>
          <img
            src="/assets/ibots_logo_transparent.png"
            alt="IBOTS"
            className="h-24 w-24 sm:h-28 sm:w-28 drop-shadow-md"
            style={!reducedMotion && scene1In ? { animation: 'logoAssemble 900ms cubic-bezier(0.22,1,0.36,1) both' } : undefined}
          />
          <h1
            className="mt-6 text-xl sm:text-3xl font-black text-slate-900 max-w-md"
            style={!reducedMotion && scene1In ? { animation: 'fadeUp 700ms ease-out 300ms both' } : undefined}
          >
            {isFa ? 'معامله‌گری هوشمندتر. بازار را پیش از حرکتش ببینید.' : 'Trade smarter. See the market before it moves.'}
          </h1>
          <p
            className="mt-2 text-xs sm:text-sm font-semibold text-slate-500"
            style={!reducedMotion && scene1In ? { animation: 'fadeUp 700ms ease-out 450ms both' } : undefined}
          >
            {isFa ? 'برای ادامه اسکرول کنید' : 'Scroll to continue'}
          </p>
        </PearlPage>
      </div>

      {/* Scene 2: live data */}
      <div ref={scene2Ref} style={{ scrollSnapAlign: 'start' }}>
        <PearlPage>
          <h2 className="text-lg sm:text-2xl font-black text-slate-900 mb-8 max-w-lg">
            {isFa ? 'اعداد واقعی، همین الان' : 'Real numbers, right now'}
          </h2>
          {(scene2In || reducedMotion) && <LiveStatRow />}
        </PearlPage>
      </div>

      {/* Scene 3: real dashboard charts, then CTA */}
      <div ref={scene3Ref} style={{ scrollSnapAlign: 'start' }}>
        <PearlPage className="!justify-start pt-20">
          <h2 className="text-lg sm:text-2xl font-black text-slate-900 mb-6 max-w-lg">
            {isFa ? 'همین داشبورد، همین الان در دسترس شماست' : 'This dashboard is ready for you, right now'}
          </h2>
          <div className="w-full max-w-5xl">
            {(scene3In || reducedMotion) && <IBOTSCinema locale={isFa ? 'fa' : 'en'} onNavigateTab={handleCinemaNavigate} />}
          </div>
          <button
            onClick={onFinish}
            className="mt-10 inline-flex items-center gap-2 rounded-2xl bg-gradient-to-r from-brand-600 to-brand-600 hover:from-brand-500 hover:to-brand-500 px-8 py-3 text-sm font-black text-white shadow-md shadow-brand-500/20 transition-all cursor-pointer"
          >
            {isFa ? 'ورود به داشبورد' : 'Enter dashboard'}
          </button>
        </PearlPage>
      </div>
    </div>
  );
};
