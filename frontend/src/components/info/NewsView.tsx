import React, { useEffect, useState } from 'react';
import { useI18n } from '../../i18n';
import { Newspaper, ArrowRight } from '../common/TailwindIcons';

interface NewsViewProps {
  onNavigateTab: (tab: string) => void;
  onBackToDashboard?: () => void;
}

interface NewsListItem {
  slug: string;
  title_fa: string;
  title_en: string;
  pairs: string | null;
  trend: string | null;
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

const trendIcon = (trend: string | null) =>
  trend === 'bullish' ? '\u{1F7E2}\u2B06\uFE0F' : trend === 'bearish' ? '\u{1F534}\u2B07\uFE0F' : '\u26AA';

export const NewsView: React.FC<NewsViewProps> = ({ onNavigateTab }) => {
  const { locale } = useI18n();
  const isEn = locale === 'en';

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
    window.history.pushState({}, '', `/news/${s}`);
    window.dispatchEvent(new PopStateEvent('popstate'));
  };

  if (error) {
    return (
      <div className="max-w-3xl mx-auto py-10 text-center text-sm text-slate-500">
        {isEn ? 'Could not load news right now.' : 'در حال حاضر اخبار بارگذاری نشد.'}
      </div>
    );
  }

  if (slug) {
    if (!article) {
      return <div className="max-w-3xl mx-auto py-10 text-center text-sm text-slate-400">...</div>;
    }
    const title = isEn ? article.title_en : article.title_fa;
    const body = isEn ? article.body_en : article.body_fa;
    const hashtags = (isEn ? article.hashtags_en : article.hashtags_fa) || '';
    const pairs = (article.pairs || '').split(',').map((p) => p.trim()).filter(Boolean);

    return (
      <div className="space-y-6 max-w-3xl mx-auto py-2 font-sans">
        <div className="inline-flex items-center gap-2 rounded-full border border-brand-200/80 bg-gradient-to-r from-brand-50 via-brand-50 to-purple-50 px-4 py-1 text-xs font-black text-brand-700 shadow-sm">
          <Newspaper className="h-3.5 w-3.5" />
          <span>{isEn ? 'IBO-TS Market News' : 'اخبار بازار IBO-TS'}</span>
        </div>
        <h1 className="text-xl sm:text-2xl font-black text-slate-900 tracking-tight leading-relaxed">{title}</h1>
        <p className="text-sm sm:text-[0.95rem] text-slate-700 leading-loose whitespace-pre-wrap">{body}</p>

        {pairs.length > 0 && (
          <div className="rounded-2xl border border-slate-200/90 overflow-hidden">
            <table className="w-full text-sm">
              <thead className="bg-slate-50">
                <tr>
                  <th className={`p-3 font-bold text-slate-500 text-xs ${isEn ? 'text-left' : 'text-right'}`}>
                    {isEn ? 'Pair' : 'جفت‌ارز'}
                  </th>
                  <th className={`p-3 font-bold text-slate-500 text-xs ${isEn ? 'text-left' : 'text-right'}`}>
                    {isEn ? 'Trend' : 'روند'}
                  </th>
                </tr>
              </thead>
              <tbody>
                {pairs.map((p) => (
                  <tr key={p} className="border-t border-slate-100">
                    <td className="p-3 font-black text-slate-800">{p}</td>
                    <td className="p-3">
                      {trendIcon(article.trend)} {article.trend === 'bullish' ? (isEn ? 'Bullish' : 'صعودی') : article.trend === 'bearish' ? (isEn ? 'Bearish' : 'نزولی') : (isEn ? 'Neutral' : 'خنثی')}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

        {hashtags && <p className="text-xs text-brand-600 font-semibold">{hashtags}</p>}
        <p className="text-xs text-slate-400 italic">
          {isEn ? 'This is market commentary, not financial advice.' : 'این صرفاً تحلیل خبری است، نه توصیه سرمایه‌گذاری.'}
        </p>

        <div className="flex items-center justify-between flex-wrap gap-3 pt-4 border-t border-slate-100">
          <button
            onClick={() => { window.history.pushState({}, '', '/news'); window.dispatchEvent(new PopStateEvent('popstate')); }}
            className="inline-flex items-center gap-2 rounded-xl border border-brand-200 text-brand-700 px-4 py-2 text-xs font-black"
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
    );
  }

  return (
    <div className="space-y-6 max-w-3xl mx-auto py-2 font-sans">
      <div className="text-center space-y-3">
        <div className="inline-flex items-center gap-2 rounded-full border border-brand-200/80 bg-gradient-to-r from-brand-50 via-brand-50 to-purple-50 px-4 py-1 text-xs font-black text-brand-700 shadow-sm">
          <Newspaper className="h-3.5 w-3.5" />
          <span>{isEn ? 'Market News' : 'اخبار بازار'}</span>
        </div>
        <h1 className="text-2xl sm:text-3xl font-black text-slate-900 tracking-tight">
          {isEn ? 'Crypto Market News' : 'اخبار بازار کریپتو'}
        </h1>
      </div>

      <div className="space-y-3">
        {(list || []).map((item) => (
          <button
            key={item.slug}
            onClick={() => goToSlug(item.slug)}
            className={`w-full flex items-center justify-between gap-3 p-4 sm:p-5 rounded-2xl border border-slate-200/90 bg-white shadow-sm hover:shadow-md transition-all font-black text-xs sm:text-sm text-slate-800 hover:text-brand-600 ${isEn ? 'text-left' : 'text-right'}`}
          >
            <span>{isEn ? item.title_en : item.title_fa}</span>
            <ArrowRight className={`h-4 w-4 flex-shrink-0 text-brand-500 ${isEn ? '' : 'rotate-180'}`} />
          </button>
        ))}
        {list && list.length === 0 && (
          <p className="text-center text-sm text-slate-400 py-6">{isEn ? 'No news yet.' : 'هنوز خبری ثبت نشده.'}</p>
        )}
      </div>
    </div>
  );
};
