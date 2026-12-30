"""CLIENT spans for outgoing calls that no OpenTelemetry instrumentation covers.

Everything else is instrumented by the ``opentelemetry-instrument`` wrapper on
the start command. SMTP (smtplib) and googleapiclient (httplib2) are not.
"""

import functools
import smtplib


def _wrap(owner, name, span_name, attributes):
    from opentelemetry import trace

    original = getattr(owner, name)
    if getattr(original, "_ibots_traced", False):
        return
    tracer = trace.get_tracer("ibots.clients")

    @functools.wraps(original)
    def traced(self, *args, **kwargs):
        with tracer.start_as_current_span(
            span_name(self), kind=trace.SpanKind.CLIENT, attributes=attributes(self)
        ):
            return original(self, *args, **kwargs)

    traced._ibots_traced = True
    setattr(owner, name, traced)


def instrument_untraced_clients() -> None:
    try:
        # send_message() and SMTP_SSL both go through SMTP.sendmail.
        # Recipients and message content are deliberately not recorded.
        _wrap(
            smtplib.SMTP,
            "sendmail",
            lambda smtp: "smtp send",
            lambda smtp: {
                "rpc.system": "smtp",
                "server.address": getattr(smtp, "_host", None) or "unknown",
            },
        )
    except ImportError:  # OpenTelemetry not installed (local dev)
        return

    try:
        from googleapiclient.http import HttpRequest
    except ImportError:
        return
    _wrap(
        HttpRequest,
        "execute",
        lambda req: req.methodId or "googleapi request",
        lambda req: {"http.request.method": req.method, "server.address": "googleapis.com"},
    )
