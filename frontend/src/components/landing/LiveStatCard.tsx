import React, { useEffect, useRef, useState } from 'react';
import { PerformanceService, PerformanceMetrics } from '../../services/performance';
import { useI18n } from '../../i18n';

/**
 * Scroll-triggered count-up stat used in the landing scroll-story.
 * Real numbers only: sourced from PerformanceService.getPerformanceAnalytics('all'),
 * the exact same live API the Performance tab uses. No fake/placeholder animation —
 * if the real value isn't loaded yet, the card shows nothing until it is.
 */
const useInView = <T extends HTMLElement>(): [React.RefObject<T>, boolean] => {
  const ref = useRef<T>(null);
  const [inView, setInView] = useState(false);
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const io = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          setInView(true);
          io.disconnect();
        }
      },
      { threshold: 0.4 }
    );
    io.observe(el);
    return () => io.disconnect();
  }, []);
  return [ref, inView];
};

const useCountUp = (target: number | null, active: boolean, durationMs = 1400) => {
  const [value, setValue] = useState(0);
  useEffect(() => {
    if (!active || target === null) return;
    const prefersReduced = typeof window !== 'undefined' && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (prefersReduced) {
      setValue(target);
      return;
    }
    let raf: number;
    const start = performance.now();
    const tick = (now: number) => {
      const t = Math.min(1, (now - start) / durationMs);
      const eased = 1 - Math.pow(1 - t, 3);
      setValue(target * eased);
      if (t < 1) raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [active, target, durationMs]);
  return value;
};

export type LiveStatKey = 'win_rate_pct' | 'cumulative_pnl_pct' | 'profit_factor' | 'sharpe_ratio' | 'total_trades';

interface LiveStatCardProps {
  statKey: LiveStatKey;
  labelFa: string;
  labelEn: string;
  suffix?: string;
  prefix?: string;
  decimals?: number;
}

export const LiveStatCard: React.FC<LiveStatCardProps> = ({ statKey, labelFa, labelEn, suffix = '', prefix = '', decimals = 1 }) => {
  const { locale } = useI18n();
  const [ref, inView] = useInView<HTMLDivElement>();
  const [metrics, setMetrics] = useState<PerformanceMetrics | null>(null);

  useEffect(() => {
    if (!inView || metrics) return;
    let mounted = true;
    PerformanceService.getPerformanceAnalytics('all').then((data) => {
      if (mounted && data) setMetrics(data.metrics);
    });
    return () => {
      mounted = false;
    };
  }, [inView, metrics]);

  const target = metrics ? Number(metrics[statKey]) : null;
  const animated = useCountUp(target, inView && target !== null);

  return (
    <div
      ref={ref}
      className="rounded-3xl border border-brand-100/90 bg-gradient-to-br from-white via-brand-50/30 to-brand-50/20 p-6 shadow-md text-center"
    >
      <div className="text-2xl sm:text-3xl font-black text-brand-600 font-mono tabular-nums">
        {target === null ? '—' : `${prefix}${animated.toLocaleString('en-US', { minimumFractionDigits: decimals, maximumFractionDigits: decimals })}${suffix}`}
      </div>
      <div className="text-[11px] font-black text-slate-600 mt-1">{locale === 'fa' ? labelFa : labelEn}</div>
    </div>
  );
};

/** Drop-in row of the 4 headline live stats, for the landing scroll-story data scene. */
export const LiveStatRow: React.FC = () => (
  <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 w-full max-w-3xl mx-auto">
    <LiveStatCard statKey="win_rate_pct" labelFa="نرخ برد کل" labelEn="Total Win Rate" suffix="%" />
    <LiveStatCard statKey="cumulative_pnl_pct" labelFa="سود تجمعی کل" labelEn="Cumulative PnL" prefix="+" suffix="%" />
    <LiveStatCard statKey="profit_factor" labelFa="ضریب سودآوری" labelEn="Profit Factor" suffix="x" decimals={2} />
    <LiveStatCard statKey="sharpe_ratio" labelFa="نسبت شارپ" labelEn="Sharpe Ratio" decimals={2} />
  </div>
);
