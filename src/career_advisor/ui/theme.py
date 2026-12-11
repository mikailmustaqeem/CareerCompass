"""Design tokens and scoped CSS for Career Compass (warm orange/cream, top navigation)."""
import streamlit as st

from .. import schema as S

TOKENS = {
    "canvas": "#FFF8EA", "surface": "#FFFFFF", "surface_muted": "#F7EFE3", "text_primary": "#1F2430",
    "text_secondary": "#4B5563", "text_muted": "#6B7280", "border": "#EAD9C4", "brand": "#C2570C",
    "brand_hover": "#A64A09", "brand_soft": "#FDF1E3", "error": "#B91C1C",
}

_CSS = """
<style>
:root{--cc-brand:@@brand@@;--cc-hover:@@brand_hover@@;--cc-soft:@@brand_soft@@;--cc-border:@@border@@;--cc-text:@@text_primary@@;--cc-text2:@@text_secondary@@;--cc-muted:@@text_muted@@;--cc-muted-bg:@@surface_muted@@;}
[data-testid="stSidebar"],[data-testid="stSidebarCollapsedControl"],[data-testid="stExpandSidebarButton"],[data-testid="stHeader"]{display:none !important;}
[data-testid="stMainBlockContainer"]{max-width:1160px;padding:12px 32px 48px 32px;margin:0 auto;}
@media (max-width:1199px){[data-testid="stMainBlockContainer"]{padding:12px 24px 48px 24px;}}
@media (max-width:767px){[data-testid="stMainBlockContainer"]{padding:8px 12px 40px 12px;}
  [data-testid="stMainBlockContainer"] h1{font-size:30px !important;line-height:38px !important;}}
[data-testid="stMainBlockContainer"] h1{font-size:32px;line-height:40px;font-weight:800;color:var(--cc-text);padding-top:0;}
[data-testid="stMainBlockContainer"] h2{font-size:22px;line-height:30px;font-weight:700;}
[data-testid="stMainBlockContainer"] h3{font-size:18px;line-height:26px;font-weight:700;}
[data-testid="stVerticalBlockBorderWrapper"]{border-radius:16px;background:#fff;box-shadow:0 1px 3px rgba(80,50,10,.06);}
.stButton button,.stDownloadButton button,[data-testid="stFormSubmitButton"] button{min-height:44px;border-radius:10px;font-weight:600;}
.stButton button[kind="primary"],[data-testid="stFormSubmitButton"] button[kind="primaryFormSubmit"]{background:var(--cc-brand);border-color:var(--cc-brand);color:#fff;}
.stButton button[kind="primary"]:hover,[data-testid="stFormSubmitButton"] button[kind="primaryFormSubmit"]:hover{background:var(--cc-hover);border-color:var(--cc-hover);color:#fff;}
[data-testid="stMetricValue"]{font-variant-numeric:tabular-nums;}
:focus-visible{outline:3px solid var(--cc-brand) !important;outline-offset:2px;}
/* ---- top navigation ---- */
.st-key-topnav{position:sticky;top:8px;z-index:1000;background:#fff;border-radius:16px;padding:10px 20px;margin-bottom:12px;box-shadow:0 4px 18px rgba(80,50,10,.10);}
.st-key-topnav [data-testid="stHorizontalBlock"]{align-items:center;gap:2px;flex-wrap:nowrap;}
@media (max-width:1000px){.st-key-topnav [data-testid="stHorizontalBlock"]{flex-wrap:wrap;}}
.st-key-topnav [data-testid="stColumn"]{min-width:0 !important;flex:0 1 auto !important;width:auto !important;}
.st-key-topnav [data-testid="stColumn"]:first-child{flex:1 1 220px !important;}
.st-key-topnav [data-testid="stPageLink-NavLink"]{background:transparent !important;border-radius:0;border-bottom:3px solid transparent;padding:6px 12px;min-height:40px;}
.st-key-topnav [data-testid="stPageLink-NavLink"] p{font-size:15px;font-weight:500;color:var(--cc-text);}
.st-key-topnav [data-testid="stPageLink-NavLink"][aria-current="page"]{border-bottom-color:var(--cc-brand);}
.st-key-topnav [data-testid="stPageLink-NavLink"][aria-current="page"] p{font-weight:700;}
.cc-logo{display:flex;align-items:center;gap:10px;white-space:nowrap;}
.cc-logo-ico{position:relative;width:34px;height:34px;border:3px solid var(--cc-brand);border-radius:50%;flex:none;}
.cc-logo-ico::after{content:"";position:absolute;left:8px;top:5px;width:12px;height:18px;background:var(--cc-brand);clip-path:polygon(60% 0,100% 100%,40% 70%,0 55%);transform:rotate(15deg);}
.cc-ico{display:inline-block;width:26px;height:26px;background:var(--cc-brand);-webkit-mask-size:contain;mask-size:contain;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat;-webkit-mask-position:center;mask-position:center;}
.cc-notice{background:var(--cc-soft);border:1px solid var(--cc-border);border-radius:12px;padding:12px 16px;color:var(--cc-text);font-size:15px;margin:8px 0;}
.cc-logo-name{font-size:20px;font-weight:800;letter-spacing:.02em;color:var(--cc-text);}
/* ---- hero ---- */
.st-key-hero{border-radius:20px;padding:56px 48px 120px 48px;min-height:360px;color:#fff;background:linear-gradient(100deg,rgba(10,30,15,.88),rgba(10,30,15,.55)),var(--cc-hero,linear-gradient(135deg,#1c4a2a,#2f6b3f 55%,#6a8f4a));background-size:cover;background-position:center;}
.st-key-hero h1,.st-key-hero p{color:#fff !important;}
.st-key-hero h1{font-size:48px !important;line-height:56px !important;font-weight:800;max-width:620px;text-wrap:balance;}
.st-key-hero p{font-size:18px;}
@media (max-width:767px){.st-key-hero{padding:32px 20px 96px 20px;}.st-key-hero h1{font-size:32px !important;line-height:40px !important;}}
.st-key-card{position:relative;z-index:2;background:#fff;border-radius:20px;padding:24px 28px;margin-top:-84px;box-shadow:0 12px 32px rgba(60,40,10,.14);}
.st-key-card [data-testid="stForm"] [data-testid="stColumn"]:last-child [data-testid="stVerticalBlock"]{align-items:flex-end;}
.st-key-card [data-testid="stForm"]{border:0;padding:0;background:transparent;}
.st-key-card h2{font-size:28px !important;line-height:36px !important;font-weight:800;}
.st-key-card [data-testid="stVerticalBlockBorderWrapper"]{box-shadow:none;}
.st-key-sidepanel{background:var(--cc-soft);border-radius:16px;padding:20px 22px;}
.st-key-sidepanel h3{font-size:22px !important;font-weight:800;}
.cc-eyebrow{font-size:13px;letter-spacing:.08em;font-weight:700;color:var(--cc-brand);margin:0 0 4px 0;}
.cc-chips{display:flex;flex-wrap:wrap;gap:8px;margin:4px 0 8px 0;}
.cc-chip{display:inline-block;padding:4px 12px;border-radius:999px;background:var(--cc-soft);border:1px solid var(--cc-border);color:#7C2D0A;font-size:14px;line-height:20px;}
.cc-badge{display:inline-block;padding:4px 10px;border-radius:999px;background:var(--cc-muted-bg);border:1px solid var(--cc-border);color:var(--cc-text);font-size:13px;}
.cc-rank{font-size:13px;font-weight:700;color:var(--cc-brand);letter-spacing:.04em;text-transform:uppercase;}
.cc-next{display:flex;gap:14px;align-items:center;margin:14px 0;}
.cc-next-ico{flex:none;width:48px;height:48px;border-radius:12px;background:#FBE3C6;display:flex;align-items:center;justify-content:center;}
.cc-next-ico svg{width:26px;height:26px;fill:var(--cc-brand);}
.cc-steps{list-style:none;display:flex;align-items:center;gap:12px;padding:0;margin:0 0 20px 0;}
.cc-step{display:flex;align-items:center;gap:10px;padding-bottom:8px;border-bottom:3px solid transparent;white-space:nowrap;font-weight:600;color:var(--cc-text);}
.cc-step.is-current{border-bottom-color:var(--cc-brand);}
.cc-step-n{width:30px;height:30px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:700;background:#EFEAE3;color:var(--cc-text);flex:none;}
.cc-step.is-current .cc-step-n,.cc-step.is-done .cc-step-n{background:var(--cc-brand);color:#fff;}
.cc-line{flex:1;height:1px;background:var(--cc-border);min-width:10px;}
.cc-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);}
@media (max-width:767px){.cc-step-t{display:none;}.cc-step.is-current .cc-step-t{display:inline;}}
.cc-err{color:@@error@@;font-size:14px;line-height:20px;margin:-8px 0 8px 0;}
.cc-num{font-size:28px;font-weight:700;font-variant-numeric:tabular-nums;color:var(--cc-text);}
.cc-ico-tune{-webkit-mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M3 17v2h6v-2H3zM3 5v2h10V5H3zm10 16v-2h8v-2h-8v-2h-2v6h2zM7 9v2H3v2h4v2h2V9H7zm14 4v-2H11v2h10zm-6-4h2V7h4V5h-4V3h-2v6z'/%3E%3C/svg%3E");mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M3 17v2h6v-2H3zM3 5v2h10V5H3zm10 16v-2h8v-2h-8v-2h-2v6h2zM7 9v2H3v2h4v2h2V9H7zm14 4v-2H11v2h10zm-6-4h2V7h4V5h-4V3h-2v6z'/%3E%3C/svg%3E");}
.cc-ico-heart{-webkit-mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z'/%3E%3C/svg%3E");mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z'/%3E%3C/svg%3E");}
.cc-ico-work{-webkit-mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M20 6h-4V4c0-1.11-.89-2-2-2h-4c-1.11 0-2 .89-2 2v2H4c-1.11 0-1.99.89-1.99 2L2 19c0 1.11.89 2 2 2h16c1.11 0 2-.89 2-2V8c0-1.11-.89-2-2-2zm-6 0h-4V4h4v2z'/%3E%3C/svg%3E");mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M20 6h-4V4c0-1.11-.89-2-2-2h-4c-1.11 0-2 .89-2 2v2H4c-1.11 0-1.99.89-1.99 2L2 19c0 1.11.89 2 2 2h16c1.11 0 2-.89 2-2V8c0-1.11-.89-2-2-2zm-6 0h-4V4h4v2z'/%3E%3C/svg%3E");}
</style>
"""


def inject_css() -> None:
    css = _CSS
    for k, v in TOKENS.items():
        css = css.replace(f"@@{k}@@", v)
    if (S.ROOT / "static" / "hero.jpg").exists():  # optional user-supplied photo
        css += '<style>:root{--cc-hero:url("app/static/hero.jpg");}</style>'
    st.html(css)
