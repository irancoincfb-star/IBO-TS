import React from 'react';

export const EntryShowcase: React.FC<{ isFa: boolean; onEnter: () => void }> = ({ isFa, onEnter }) => {
  const lang = isFa ? 'fa' : 'en';
  const count = isFa ? 12 : 9;
  return (
    <>
      <img src="/assets/ibots_logo_transparent.png" alt="IBO-TS" className="h-20 w-20" />
      <h1 className="mt-4 max-w-xl text-xl sm:text-3xl font-bold leading-relaxed text-slate-900">
        {isFa ? 'معامله‌گری هوشمندتر. بازار را پیش از حرکتش ببینید.' : 'Trade smarter. See the market before it moves.'}
      </h1>
      <button type="button" onClick={onEnter} className="mt-5 rounded-2xl bg-slate-900 px-8 py-3 text-sm font-bold text-white shadow-lg">
        {isFa ? 'ورود به داشبورد' : 'Enter dashboard'}
      </button>
      <div className="mt-8 flex w-[calc(100%+2rem)] max-w-5xl flex-col gap-4 sm:w-full sm:gap-10">
        {Array.from({ length: count }, (_, i) => (
          <img
            key={i}
            src={`/dist/assets/entry/${lang}-${i + 1}.webp`}
            alt={`IBO-TS ${i + 1}`}
            width={1376}
            height={768}
            loading={i < 2 ? 'eager' : 'lazy'}
            className="h-auto w-full rounded-xl sm:rounded-3xl shadow-xl shadow-slate-300/40"
          />
        ))}
      </div>
    </>
  );
};
