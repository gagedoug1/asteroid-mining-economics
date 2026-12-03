"""Display-only formatting. Never modifies model inputs or result values."""
import functools
import html
import math
import re
import textwrap
from urllib.parse import urlparse
import pandas as pd
import streamlit as _st

_EMOJI = re.compile('[\U0001F300-\U0001FAFF\u2600-\u27BF\uFE0F\u200D]')
_ACRONYMS = {'npv': 'NPV', 'roi': 'ROI', 'pgm': 'PGM', 'pgms': 'PGMs',
    'jpl': 'JPL', 'nasa': 'NASA', 'sbdb': 'SBDB', 'leo': 'LEO', 'trl': 'TRL',
    'capex': 'CAPEX', 'isp': 'Isp', 'au': 'AU', 'csv': 'CSV', 'ai': 'AI',
    'h2': 'H2', 'ntp': 'NTP', 'sep': 'SEP', 'api': 'API', 'bemr': 'BEMR'}


def sentence_label(value):
    value = str(value).strip()
    if value and value.isupper():
        value = value.lower()
        value = value[0].upper() + value[1:]
        for word, replacement in _ACRONYMS.items():
            value = re.sub(r'\b' + word + r'\b', replacement, value, flags=re.I)
    return value


def clean_text(value):
    if not isinstance(value, str):
        return value
    value = _EMOJI.sub('', value)
    for phrase in ('MINOR SUPPLIER', 'MAJOR SUPPLIER', 'SIGNIFICANT SUPPLIER',
                   'OVERSUPPLY', 'ABSORPTION STRESS', 'CRITICAL', 'WARNING'):
        value = value.replace(phrase + ':', sentence_label(phrase) + ':')
    value = re.sub(r'\s*\(Phase \d+(?:\.\d+)?\)', '', value)
    value = re.sub(r'(?m)^(\s*#{1,6})[ \t]+(.+)$',
        lambda m: m[1] + ' ' + sentence_label(m[2]), value)
    value = re.sub(r'\*\*([^*\n]+)\*\*',
        lambda m: '**' + sentence_label(m[1]) + '**', value)
    if '\n' not in value and '<' not in value:
        value = sentence_label(value)
    return value.strip()


def money(value):
    if value is None:
        return 'Not specified'
    value = float(value)
    if not math.isfinite(value):
        return 'Not attainable' if value > 0 else 'Not available'
    return f'-${abs(value):,.0f}' if value < 0 else f'${value:,.0f}'


def _cell(value, column):
    try:
        if value is None or pd.isna(value):
            return 'Not specified'
    except (TypeError, ValueError):
        pass
    name = str(column).lower().replace('_', ' ')
    if isinstance(value, (float, int)) and not isinstance(value, bool):
        if not math.isfinite(value):
            return 'Not reached' if value > 0 else 'Not available'
        if 'discount rate' in name:
            return f'{value:.0%}'
        if 'roi' in name or name.endswith('%'):
            return f'{value:,.2f}%'
        if any(w in name for w in ('npv', 'cost', 'revenue', 'capex', 'price', 'savings', 'value ($)', 'present value')):
            return money(value)
        if isinstance(value, int) or float(value).is_integer():
            return f'{value:,.0f}'
        return f'{value:,.4f}'.rstrip('0').rstrip('.')
    if isinstance(value, bool):
        return 'Yes' if value else 'No'
    return str(clean_text(value))


def _html_cell(value, column):
    display = _cell(value, column)
    if isinstance(value, str) and urlparse(value).scheme in ('http', 'https'):
        return f'<a href="{html.escape(value, quote=True)}" target="_blank" rel="noopener noreferrer">View source</a>'
    return html.escape(display)


def display_table(data, *args, **kwargs):
    """Wrap every cell; use responsive record cards for wide comparisons."""
    if isinstance(getattr(data, 'data', None), pd.DataFrame):
        data = data.data  # pandas Styler, when present
    frame = data.copy() if isinstance(data, pd.DataFrame) else pd.DataFrame(data)
    if not kwargs.get('hide_index', False) and not isinstance(frame.index, pd.RangeIndex):
        frame = frame.rename_axis(frame.index.name or 'Item').reset_index()
    if frame.empty:
        _st.caption('No results to display.')
        return
    labels = [str(clean_text(str(c).replace('_', ' '))) for c in frame.columns]
    if len(frame.columns) > 7:
        records = []
        for row in frame.itertuples(index=False, name=None):
            heading = _html_cell(row[0], frame.columns[0])
            fields = ''.join(f'<div class="result-field"><span>{html.escape(label)}</span>'
                f'<div>{_html_cell(value, column)}</div></div>'
                for column, label, value in zip(frame.columns[1:], labels[1:], row[1:]))
            records.append(f'<section class="result-record"><h4>{heading}</h4><div class="result-grid">{fields}</div></section>')
        _st.markdown('<div class="result-records">' + ''.join(records) + '</div>', unsafe_allow_html=True)
    else:
        head = ''.join(f'<th>{html.escape(label)}</th>' for label in labels)
        rows = ''.join('<tr>' + ''.join(f'<td>{_html_cell(value, column)}</td>'
            for column, value in zip(frame.columns, row)) + '</tr>'
            for row in frame.itertuples(index=False, name=None))
        _st.markdown(f'<div class="readable-table"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>', unsafe_allow_html=True)


def display_metric(label, value, delta=None, **kwargs):
    # Use the original Streamlit component so the app's existing gradient,
    # IBM Plex Mono font, colored deltas and spacing apply again.
    display_value = re.sub(r'^\$-', '-$', str(value))
    return _st.metric(clean_text(label), display_value, delta=delta, **kwargs)


def install_styles():
    _st.markdown('''<style>
    [data-testid="stMetricValue"] {font-size: clamp(1.1rem, 1.8vw, 1.8rem); min-width: 0;}
    [data-testid="stMetricValue"], [data-testid="stMetricValue"] > div {
        white-space: nowrap; word-break: normal; overflow-wrap: normal; text-overflow: clip;}
    @supports (font-size: 1cqw) {
        [data-testid="stMetric"] {container-type: inline-size; min-width: 0;}
        [data-testid="stMetricValue"] {font-size: clamp(1rem, 7.6cqw, 1.8rem);}
    }
    @media (max-width: 900px) {
        [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] [data-testid="stMetric"]) {
            flex-wrap: wrap;
        }
        [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] [data-testid="stMetric"]) > [data-testid="stColumn"] {
            min-width: min(100%, 250px); flex: 1 1 250px;
        }
    }
    .readable-table {width: 100%; margin: .4rem 0 1.4rem;}
    .readable-table table {width: 100%; table-layout: fixed; border-collapse: collapse; font-size: .88rem;}
    .readable-table th, .readable-table td {padding: .75rem .7rem; text-align: left; vertical-align: top;
        white-space: normal; overflow-wrap: anywhere; border-bottom: 1px solid #30363d;}
    .readable-table th {font-weight: 500; color: #9aa7b6; background: rgba(22,27,34,.65);}
    .readable-table td {color: #d7e0eb; font-variant-numeric: tabular-nums;}
    .result-record {border: 1px solid #30363d; border-radius: 9px; padding: 1.1rem 1.2rem; margin-bottom: 1rem;
        background: rgba(13,17,23,.55);}
    .result-record h4 {margin: 0 0 .9rem; font-size: 1rem; color: #c7ddf5; overflow-wrap: anywhere;}
    .result-grid {display: grid; grid-template-columns: repeat(auto-fit,minmax(min(180px,100%),1fr)); gap: .9rem 1.5rem;}
    .result-field {min-width: 0; overflow-wrap: anywhere; white-space: normal;}
    .result-field > span {color: #9aa7b6; font-size: .78rem; display: block; margin-bottom: .25rem;}
    .result-field > div {color: #e6edf3; font-size: .9rem; font-variant-numeric: tabular-nums;}
    .readable-table a, .result-record a {color: #79c0ff;}
    </style>''', unsafe_allow_html=True)


class _Presentation:
    """Delegate to Streamlit; normalize visible text, never options or keys."""
    _text_methods = {'markdown', 'caption', 'info', 'warning', 'error', 'success',
        'header', 'subheader', 'title', 'button', 'download_button', 'checkbox',
        'selectbox', 'multiselect', 'slider', 'select_slider', 'number_input',
        'text_input', 'text_area', 'expander', 'spinner', 'radio'}

    def __getattr__(self, name):
        if name == 'dataframe':
            return display_table
        if name == 'metric':
            return display_metric
        original = getattr(_st, name)
        if name == 'tabs':
            return lambda tabs, **kw: original([clean_text(t) for t in tabs], **kw)
        if name not in self._text_methods:
            return original
        @functools.wraps(original)
        def wrapped(*args, **kwargs):
            args = list(args)
            if args and isinstance(args[0], str) and not (name == 'markdown' and kwargs.get('unsafe_allow_html')):
                if name in ('markdown', 'caption', 'info', 'warning', 'error', 'success'):
                    # Dedent BEFORE strip/heading cleanup: stripping the first
                    # line alone turns subsequent source indentation into code.
                    args[0] = textwrap.dedent(args[0])
                args[0] = clean_text(args[0])
                if name in ('markdown', 'caption', 'info', 'warning', 'error', 'success'):
                    # Dollar amounts are text, not paired inline LaTeX delimiters.
                    args[0] = re.sub(r'(?<!\\)\$', r'\\$', args[0])
            for key in ('label', 'help'):
                if isinstance(kwargs.get(key), str):
                    kwargs[key] = clean_text(kwargs[key])
            return original(*args, **kwargs)
        return wrapped


ui = _Presentation()
