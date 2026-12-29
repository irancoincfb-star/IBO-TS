import React, { useEffect, useState } from 'react';
import { useI18n } from '../../i18n';
import { Newspaper, ArrowRight } from '../common/TailwindIcons';

interface NewsViewProps {
  onNavigateTab?: (tab: string) => void;
  onBackToDashboard?: () => void;
}

interface NewsListItem {
  slug: string;
  title_fa: string;
  title_en: string;
  excerpt_fa: string;
  excerpt_en: string;
  hashtags_fa: string | null;
  hashtags_en: string | null;
  pairs: string | null;
  trend: string | null;
  source_name: string | null;
  published_at: string | null;
}

interface NewsArticle {
  slug: string;
  title_fa: string;
  title_en: string;
  body_fa: string;
  body_en: string;
  hashtags_fa: string | null;
  hashtags_en: string | null;
  pairs: string | null;
  trend: string | null;
  source_name: string | null;
  source_url: string | null;
  published_at: string | null;
}

const LOGO_SRC = '/dist/assets/ibots_logo_transparent.png';

const trendMeta = (trend: string | null, isEn: boolean) => {
  if (trend === 'bullish') {
    return { emoji: '\u{1F7E2}\u2B06\uFE0F', label: isEn ? 'Bullish' : 'صعودی', cls: 'bg-emerald-50 text-emerald-700 border-emerald-200' };
  }
  if (trend === 'bearish') {
    return { emoji: '\u{1F534}\u2B07\uFE0F', label: isEn ? 'Bearish' : 'نزولی', cls: 'bg-rose-50 text-rose-700 border-rose-200' };
  }
  return { emoji: '\u26AA', label: isEn ? 'Neutral' : 'خنثی', cls: 'bg-slate-50 text-slate-600 border-slate-200' };
};

export const NewsView: React.FC<NewsViewProps> = () => {
  const { locale } = useI18n();
  const isEn = locale === 'en';
  const dir = isEn ? 'ltr' : 'rtl';
  const align = isEn ? 'text-left' : 'text-right';

  const readSlug = () => {
    if (typeof window === 'undefined') return null;
    const m = window.location.pathname.match(/^\/news\/([^/]+)\/?$/i);
    return m ? decodeURIComponent(m[1]) : null;
  };

  const [slug, setSlug] = useState<string | null>(readSlug);

  useEffect(() => {
    const onPop = () => setSlug(readSlug());
    window.addEventListener('popstate', onPop);
    return () => window.removeEventListener('popstate', onPop);
  }, []);

  const [list, setList] = useState<NewsListItem[] | null>(null);
  const [article, setArticle] = useState<NewsArticle | null>(null);
  const [error, setError] = useState(false);

  // Inject real JSON-LD structured data for the currently viewed article so
  // crawlers that execute JS (Googlebot does) see proper NewsArticle markup,
  // matching what the server-rendered /news/{slug} fallback already provides.
  useEffect(() => {
    if (!article) return;
    const title = isEn ? article.title_en : article.title_fa;
    const body = isEn ? article.body_en : article.body_fa;
    const script = document.createElement('script');
    script.type = 'application/ld+json';
    script.id = 'ibo-news-jsonld';
    script.textContent = JSON.stringify({
      '@context': 'https://schema.org',
      '@type': 'NewsArticle',
      headline: title,
      description: body.slice(0, 200),
      datePublished: article.published_at,
      dateModified: article.published_at,
      author: { '@type': 'Organization', name: 'IBO-TS Editorial Desk' },
      publisher: { '@type': 'Organization', name: 'IBO-TS', url: 'https://ibo-ts.com' },
      mainEntityOfPage: `https://${isEn ? 'ibo-ts.com' : 'ibo-ts.ir'}/news/${article.slug}`,
    });
    document.head.appendChild(script);
    return () => { document.getElementById('ibo-news-jsonld')?.remove(); };
  }, [article, isEn]);

  useEffect(() => {
    setError(false);
    if (slug) {
      setArticle(null);
      fetch(`/api/v1/news/article/${encodeURIComponent(slug)}`)
        .then((r) => (r.ok ? r.json() : Promise.reject()))
        .then((data) => setArticle(data))
        .catch(() => setError(true));
    } else {
      setList(null);
      fetch('/api/v1/news/feed.json?limit=30')
        .then((r) => (r.ok ? r.json() : Promise.reject()))
        .then((data) => setList(data.items || []))
        .catch(() => setError(true));
    }
  }, [slug]);

  const goToSlug = (s: string) => {
    window.history.pushState({ tab: 'news' }, '', `/news/${s}`);
    setSlug(s);
    window.scrollTo({ top: 0 });
  };

  const goToList = () => {
    window.history.pushState({ tab: 'news' }, '', '/news');
    setSlug(null);
  };

  if (error) {
    return (
      <div className="max-w-3xl mx-auto py-10 text-center text-sm text-slate-500">
        {isEn ? 'Could not load news right now.' : 'در حال حاضر اخبار بارگذاری نشد.'}
      </div>
    );
  }

  // ---------------------------------------------------------------- ARTICLE
  if (slug) {
    if (!article) {
      return <div className="max-w-3xl mx-auto py-10 text-center text-sm text-slate-400">...</div>;
    }
    const title = isEn ? article.title_en : article.title_fa;
    const body = isEn ? article.body_en : article.body_fa;
    const hashtags = (isEn ? article.hashtags_en : article.hashtags_fa) || '';
    const pairs = (article.pairs || '').split(',').map((p) => p.trim()).filter(Boolean);
    const trend = trendMeta(article.trend, isEn);

    return (
      <div dir={dir} className="space-y-6 max-w-3xl mx-auto py-2 font-sans">
        <div className="rounded-3xl border border-slate-200/90 bg-white shadow-sm overflow-hidden">
          <div className="p-5 sm:p-7 space-y-4">
            <div className={`flex items-center gap-3 ${isEn ? '' : 'flex-row-reverse justify-end'}`}>
              <img src={LOGO_SRC} alt="IBO-TS" className="h-9 w-9 rounded-xl object-contain shrink-0" />
              <div className="inline-flex items-center gap-2 rounded-full border border-brand-200/80 bg-gradient-to-r from-brand-50 via-brand-50 to-purple-50 px-3 py-1 text-[11px] font-black text-brand-700">
                <Newspaper className="h-3 w-3" />
                <span>{isEn ? 'IBO-TS Market News' : 'اخبار بازار IBO-TS'}</span>
              </div>
            </div>

            <h1 className={`text-xl sm:text-2xl font-black text-slate-900 tracking-tight leading-relaxed ${align}`}>
              {title}
            </h1>

            <p className={`text-sm sm:text-[0.95rem] text-slate-700 leading-loose whitespace-pre-wrap ${align}`}>
              {body}
            </p>

            {article.source_name && (
              <p className={`text-xs text-slate-400 ${align}`}>
                {isEn ? `Source: ${article.source_name}` : `به نقل از: ${article.source_name}`}
              </p>
            )}

            {pairs.length > 0 && (
              <div className="rounded-2xl border border-slate-200/90 overflow-hidden">
                <div className={`flex items-center gap-2 px-3 py-2 border-b border-slate-100 text-xs font-black ${trend.cls}`}>
                  <span>{trend.emoji}</span>
                  <span>{trend.label} · {pairs.length} {isEn ? 'pairs affected' : 'جفت‌ارز تحت تأثیر'}</span>
                </div>
                <table className="w-full text-sm">
                  <tbody>
                    {pairs.map((p, i) => (
                      <tr key={p} className={i % 2 ? 'bg-slate-50/60' : ''}>
                        <td className={`p-2.5 px-4 font-black text-slate-800 ${align}`}>{p}</td>
                        <td className={`p-2.5 px-4 text-xs ${isEn ? 'text-right' : 'text-left'}`}>
                          {trend.emoji} {trend.label}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}

            {hashtags && <p className={`text-xs text-brand-600 font-semibold ${align}`}>{hashtags}</p>}
            <p className={`text-xs text-slate-400 italic ${align}`}>
              {isEn ? 'This is market commentary, not financial advice.' : 'این صرفاً تحلیل خبری است، نه توصیه سرمایه‌گذاری.'}
            </p>

            <div className={`rounded-2xl border border-brand-100 bg-gradient-to-br from-brand-50/60 to-purple-50/40 p-4 space-y-2 ${align}`}>
              <p className="text-xs font-black text-slate-800">
                {isEn
                  ? 'Join the IBO-TS community for free live crypto signals and real-time pair updates:'
                  : 'برای دریافت رایگان سیگنال‌های لحظه‌ای کریپتو و رصد زنده‌ی جفت‌ارزها، به کامیونیتی IBO-TS بپیوندید:'}
              </p>
              <div className="flex flex-wrap gap-2">
                <a href="https://t.me/IBOTradingSignalsBot" target="_blank" rel="noopener noreferrer"
                   className="text-xs font-bold text-brand-700 underline underline-offset-2">
                  {isEn ? 'IBO-TS Telegram Trading Bot' : 'ربات معامله‌گر تلگرامی IBO-TS'}
                </a>
                <span className="text-slate-300">·</span>
                <a href={isEn ? 'https://ibo-ts.ir/news' : 'https://ibo-ts.com/news'} className="text-xs font-bold text-brand-700 underline underline-offset-2">
                  {isEn ? 'Persian edition: IBO-TS.ir' : 'نسخه‌ی انگلیسی: IBO-TS.com'}
                </a>
                <span className="text-slate-300">·</span>
                <a href={`${isEn ? 'https://ibo-ts.com' : 'https://ibo-ts.ir'}/affiliate`} className="text-xs font-bold text-brand-700 underline underline-offset-2">
                  {isEn ? 'Affiliate & partnership program' : 'برنامه همکاری در فروش (افیلیت)'}
                </a>
              </div>
            </div>
          </div>

          <div className="flex items-center justify-between flex-wrap gap-3 px-5 sm:px-7 py-4 border-t border-slate-100 bg-slate-50/50">
            <button
              onClick={goToList}
              className="inline-flex items-center gap-2 rounded-xl border border-brand-200 bg-white text-brand-700 px-4 py-2 text-xs font-black"
            >
              <ArrowRight className={`h-4 w-4 ${isEn ? 'rotate-180' : ''}`} />
              <span>{isEn ? 'Back to news' : 'بازگشت به اخبار'}</span>
            </button>
            <a
              href={`${isEn ? 'https://ibo-ts.ir' : 'https://ibo-ts.com'}/news/${article.slug}`}
              className="inline-flex items-center gap-2 rounded-xl bg-gradient-to-r from-brand-600 to-purple-600 text-white px-4 py-2 text-xs font-black"
            >
              <span>{isEn ? 'نسخه فارسی' : 'English version'}</span>
            </a>
          </div>
        </div>
      </div>
    );
  }

  // ------------------------------------------------------------------- LIST
  return (
    <div dir={dir} className="space-y-6 max-w-3xl mx-auto py-2 font-sans">
      <div className="text-center space-y-3">
        <div className="inline-flex items-center gap-2 rounded-full border border-brand-200/80 bg-gradient-to-r from-brand-50 via-brand-50 to-purple-50 px-4 py-1 text-xs font-black text-brand-700 shadow-sm">
          <Newspaper className="h-3.5 w-3.5" />
          <span>{isEn ? 'Market News' : 'اخبار بازار'}</span>
        </div>
        <h1 className="text-2xl sm:text-3xl font-black text-slate-900 tracking-tight">
          {isEn ? 'Crypto Market News' : 'اخبار بازار کریپتو'}
        </h1>
      </div>

      <div className="grid gap-3.5 sm:grid-cols-2">
        {(list || []).map((item) => {
          const title = isEn ? item.title_en : item.title_fa;
          const excerpt = isEn ? item.excerpt_en : item.excerpt_fa;
          const trend = trendMeta(item.trend, isEn);
          const pairCount = (item.pairs || '').split(',').map((p) => p.trim()).filter(Boolean).length;
          return (
            <button
              key={item.slug}
              onClick={() => goToSlug(item.slug)}
              className="group text-start flex flex-col gap-3 p-4 sm:p-5 rounded-2xl border border-slate-200/90 bg-white shadow-sm hover:shadow-lg hover:border-brand-200 transition-all"
            >
              <div className={`flex items-center gap-2.5 ${isEn ? '' : 'flex-row-reverse'}`}>
                <img src={LOGO_SRC} alt="IBO-TS" className="h-7 w-7 rounded-lg object-contain shrink-0" />
                <h3 className={`font-black text-sm text-slate-900 group-hover:text-brand-600 leading-snug flex-1 ${align}`}>
                  {title}
                </h3>
              </div>

              <p className={`text-xs text-slate-500 leading-relaxed line-clamp-3 ${align}`}>{excerpt}</p>

              <div className={`flex items-center gap-2 flex-wrap mt-auto pt-2 ${isEn ? '' : 'flex-row-reverse'}`}>
                <span className={`text-[10px] font-black px-2 py-1 rounded-full border ${trend.cls}`}>
                  {trend.emoji} {trend.label}
                </span>
                {pairCount > 0 && (
                  <span className="text-[10px] font-bold px-2 py-1 rounded-full border border-slate-200 text-slate-500">
                    {pairCount} {isEn ? 'pairs' : 'جفت‌ارز'}
                  </span>
                )}
                <span className="ms-auto">
                  <ArrowRight className={`h-3.5 w-3.5 text-brand-400 ${isEn ? '' : 'rotate-180'}`} />
                </span>
              </div>
            </button>
          );
        })}
        {list && list.length === 0 && (
          <p className="col-span-full text-center text-sm text-slate-400 py-6">
            {isEn ? 'No news yet.' : 'هنوز خبری ثبت نشده.'}
          </p>
        )}
      </div>
    </div>
  );
};
