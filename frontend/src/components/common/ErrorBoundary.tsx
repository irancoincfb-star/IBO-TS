import { Component, ErrorInfo, ReactNode } from 'react';
import { ErrorPage, StatusLocale } from '../status/StatusPages';

interface Props {
  children: ReactNode;
}

interface State {
  hasError: boolean;
  error: Error | null;
}

export class ErrorBoundary extends Component<Props, State> {
  public state: State = {
    hasError: false,
    error: null,
  };

  public static getDerivedStateFromError(error: Error): State {
    return { hasError: true, error };
  }

  public componentDidCatch(error: Error, errorInfo: ErrorInfo) {
    console.error('[ErrorBoundary caught error]:', error, errorInfo);
  }

  public handleReload = () => {
    window.location.reload();
  };

  public render() {
    if (this.state.hasError) {
      const isEn = typeof document !== 'undefined' && (document.documentElement.lang === 'en' || document.documentElement.dir === 'ltr');
      const locale: StatusLocale = isEn ? 'en' : 'fa';
      return <ErrorPage locale={locale} onRetry={this.handleReload} fullScreen />;
    }

    return this.props.children;
  }
}

