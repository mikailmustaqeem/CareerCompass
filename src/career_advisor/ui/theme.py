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
[data-testid="stMainBlockContainer"]{max-width:none;width:100%;padding:12px clamp(12px,2.2vw,44px) 56px;margin:0;}
@media (max-width:767px){
  [data-testid="stMainBlockContainer"] h1{font-size:30px !important;line-height:38px !important;}}
[data-testid="stMainBlockContainer"] h1{font-size:32px;line-height:40px;font-weight:800;color:var(--cc-text);padding-top:0;}
[data-testid="stMainBlockContainer"] h2{font-size:22px;line-height:30px;font-weight:700;}
[data-testid="stMainBlockContainer"] h3{font-size:18px;line-height:26px;font-weight:700;}
[data-testid="stVerticalBlockBorderWrapper"]{border-radius:16px;background:#fff;box-shadow:0 1px 3px rgba(80,50,10,.06);}
[data-testid="stMetricValue"]{font-variant-numeric:tabular-nums;}
:focus-visible{outline:3px solid var(--cc-brand) !important;outline-offset:2px;}
/* ---- hero ---- */
:is(.st-key-hero,.st-key-herotall){border-radius:22px;padding:clamp(28px,5vw,72px) clamp(24px,4vw,64px) 132px;color:#fff;overflow:hidden;
  background:linear-gradient(90deg,#0f2418 0%,#0f2418 30%,rgba(15,36,24,.78) 46%,rgba(15,36,24,0) 70%),var(--cc-hero,linear-gradient(135deg,#1c4a2a,#2f6b3f 55%,#6a8f4a)) right center/auto 100% no-repeat,#0f2418;}
.st-key-hero{min-height:clamp(340px,42vh,520px);}
.st-key-herotall{min-height:clamp(440px,calc(100vh - 150px),860px);display:flex;flex-direction:column;justify-content:center;padding-bottom:160px;}
:is(.st-key-hero,.st-key-herotall) h1,:is(.st-key-hero,.st-key-herotall) p{color:#fff !important;}
:is(.st-key-hero,.st-key-herotall) h1{font-size:clamp(34px,4.4vw,68px) !important;line-height:1.08 !important;font-weight:800;max-width:min(620px,48%);text-wrap:balance;}
:is(.st-key-hero,.st-key-herotall) p{font-size:clamp(16px,1.4vw,21px);max-width:min(560px,48%);}
@media (max-width:900px){:is(.st-key-hero,.st-key-herotall){background:linear-gradient(180deg,rgba(15,36,24,.92) 0%,rgba(15,36,24,.78) 60%,rgba(15,36,24,.55) 100%),var(--cc-hero,linear-gradient(135deg,#1c4a2a,#2f6b3f)) 70% center/cover no-repeat,#0f2418;padding:28px 20px 100px;}
  :is(.st-key-hero,.st-key-herotall) h1,:is(.st-key-hero,.st-key-herotall) p{max-width:100%;}}
.st-key-card{position:relative;z-index:2;background:#fff;border-radius:20px;padding:24px 28px;margin-top:-96px;box-shadow:0 12px 32px rgba(60,40,10,.14);}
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
.cc-eyebrow-step{font-size:13px;letter-spacing:.1em;font-weight:700;color:var(--cc-brand);margin:0 0 6px;}
.cc-journey{list-style:none;padding:0;margin:18px 0 6px;border-top:1px solid #F0DCC0;}
.cc-journey li{display:flex;align-items:center;gap:10px;padding:10px 0;font-size:15px;color:var(--cc-text2);border-bottom:1px solid #F0DCC0;}
.cc-journey li.is-current{color:var(--cc-text);font-weight:700;}
.cc-journey .dot{width:22px;height:22px;border-radius:50%;border:2px solid #D8C3A6;display:flex;align-items:center;justify-content:center;font-size:12px;flex:none;}
.cc-journey li.is-current .dot{border-color:var(--cc-brand);background:var(--cc-brand);color:#fff;}
.cc-journey li.is-done .dot{border-color:var(--cc-brand);color:var(--cc-brand);}
.cc-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);}
.cc-ring-wrap{display:flex;align-items:center;gap:12px;justify-content:flex-end;}
.cc-ring{width:76px;height:76px;border-radius:50%;display:flex;align-items:center;justify-content:center;position:relative;flex:none;}
.cc-ring::before{content:"";position:absolute;inset:8px;border-radius:50%;background:#fff;}
.cc-ring span{position:relative;font-weight:800;font-size:16px;font-variant-numeric:tabular-nums;color:var(--cc-text);}
.cc-ring-label{font-size:12px;color:var(--cc-muted);line-height:1.3;max-width:80px;}
[data-testid="stButtonGroup"] [role="radiogroup"]{flex-wrap:wrap !important;gap:8px !important;}
[data-testid="stButtonGroup"] button[role="radio"]{border-radius:999px !important;min-height:42px;padding:0 18px;border:1.5px solid #E4D6C3 !important;background:#fff !important;color:var(--cc-text) !important;font-size:15px;}
[data-testid="stButtonGroup"] button[role="radio"]:hover{border-color:var(--cc-brand) !important;background:var(--cc-soft) !important;transform:translateY(-1px);}
[data-testid="stButtonGroup"] button[role="radio"][aria-checked="true"]{background:var(--cc-brand) !important;border-color:var(--cc-brand) !important;color:#fff !important;box-shadow:0 4px 12px rgba(194,87,12,.25);}
[data-testid="stButtonGroup"] button[role="radio"][aria-checked="true"] p{color:#fff !important;}
:is(.st-key-hero,.st-key-herotall) button{white-space:nowrap;padding:0 30px;min-height:52px;}
:is(.st-key-hero,.st-key-herotall) button p{max-width:none !important;font-size:16px !important;color:#fff !important;}
.cc-journey{padding-left:0 !important;margin-left:0 !important;}
.cc-err{color:@@error@@;font-size:14px;line-height:20px;margin:-8px 0 8px 0;}
.cc-num{font-size:28px;font-weight:700;font-variant-numeric:tabular-nums;color:var(--cc-text);}
.cc-ico-tune{-webkit-mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M3 17v2h6v-2H3zM3 5v2h10V5H3zm10 16v-2h8v-2h-8v-2h-2v6h2zM7 9v2H3v2h4v2h2V9H7zm14 4v-2H11v2h10zm-6-4h2V7h4V5h-4V3h-2v6z'/%3E%3C/svg%3E");mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M3 17v2h6v-2H3zM3 5v2h10V5H3zm10 16v-2h8v-2h-8v-2h-2v6h2zM7 9v2H3v2h4v2h2V9H7zm14 4v-2H11v2h10zm-6-4h2V7h4V5h-4V3h-2v6z'/%3E%3C/svg%3E");}
.cc-ico-heart{-webkit-mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z'/%3E%3C/svg%3E");mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z'/%3E%3C/svg%3E");}
.cc-ico-work{-webkit-mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M20 6h-4V4c0-1.11-.89-2-2-2h-4c-1.11 0-2 .89-2 2v2H4c-1.11 0-1.99.89-1.99 2L2 19c0 1.11.89 2 2 2h16c1.11 0 2-.89 2-2V8c0-1.11-.89-2-2-2zm-6 0h-4V4h4v2z'/%3E%3C/svg%3E");mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M20 6h-4V4c0-1.11-.89-2-2-2h-4c-1.11 0-2 .89-2 2v2H4c-1.11 0-1.99.89-1.99 2L2 19c0 1.11.89 2 2 2h16c1.11 0 2-.89 2-2V8c0-1.11-.89-2-2-2zm-6 0h-4V4h4v2z'/%3E%3C/svg%3E");}

.cc-logo-ico{position:relative;width:34px;height:34px;border:3px solid var(--cc-brand);border-radius:50%;flex:none;}
.cc-logo-ico::after{content:"";position:absolute;left:8px;top:5px;width:12px;height:18px;background:var(--cc-brand);clip-path:polygon(60% 0,100% 100%,40% 70%,0 55%);transform:rotate(15deg);}
.cc-ico{display:inline-block;width:26px;height:26px;background:var(--cc-brand);-webkit-mask-size:contain;mask-size:contain;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat;-webkit-mask-position:center;mask-position:center;}
.cc-notice{background:var(--cc-soft);border:1px solid var(--cc-border);border-radius:12px;padding:12px 16px;color:var(--cc-text);font-size:15px;margin:8px 0;}
/* ================= motion system ================= */
:root{--cc-ease:cubic-bezier(.4,0,.2,1);--cc-t:.22s;}
@keyframes cc-in{from{opacity:0;transform:translateY(10px);}to{opacity:1;transform:none;}}
@keyframes cc-pop{from{opacity:0;transform:translateY(-6px) scale(.98);}to{opacity:1;transform:none;}}
@keyframes cc-fade{from{opacity:0;}to{opacity:1;}}
/* page / content entrance: new elements ease in (runs on route changes and when results appear) */
[data-testid="stMainBlockContainer"] .stElementContainer,[data-testid="stMainBlockContainer"] [data-testid="stExpander"]{animation:cc-in .38s var(--cc-ease) both;}
.st-key-topnav .stElementContainer{animation:none;}
.stAppViewContainer{animation:cc-fade .3s var(--cc-ease) both;}
button,a,input,[role="combobox"],[role="option"],summary,[data-testid="stVerticalBlockBorderWrapper"]{transition:background-color var(--cc-t) var(--cc-ease),border-color var(--cc-t) var(--cc-ease),color var(--cc-t) var(--cc-ease),box-shadow var(--cc-t) var(--cc-ease),transform var(--cc-t) var(--cc-ease),opacity var(--cc-t) var(--cc-ease);}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.001ms !important;animation-delay:0s !important;transition-duration:.001ms !important;scroll-behavior:auto !important;}}

/* ================= top navigation ================= */
[data-testid="stLayoutWrapper"]:has(> .st-key-topnav){position:sticky;top:12px;z-index:1000;}
.st-key-topnav{position:relative;background:rgba(255,255,255,.96);backdrop-filter:saturate(1.2) blur(8px);border:1px solid var(--cc-border);border-radius:18px;padding:10px 14px 10px 20px;margin-bottom:16px;box-shadow:0 8px 28px rgba(80,50,10,.10);
  transition:transform .4s var(--cc-ease),opacity .3s var(--cc-ease),box-shadow .3s var(--cc-ease);will-change:transform;}
.st-key-topnav.cc-hide{transform:translateY(-130%);opacity:0;pointer-events:none;box-shadow:none;}
.st-key-topnav{display:flex;flex-direction:row;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px 20px;}
.st-key-topnav>[data-testid="stElementContainer"],.st-key-topnav>.stElementContainer{width:auto !important;flex:0 0 auto;}
.st-key-navlinks{display:flex;flex-direction:row;flex-wrap:nowrap;align-items:center;justify-content:center;gap:4px;flex:1 1 auto;width:auto !important;}
.st-key-navlinks .stElementContainer{width:auto !important;flex:0 0 auto;}
.st-key-topnav [data-testid="stPageLink-NavLink"]{position:relative;display:inline-flex;align-items:center;background:transparent !important;border-radius:10px;padding:9px 14px;min-height:40px;white-space:nowrap;}
.st-key-topnav [data-testid="stPageLink-NavLink"] p{font-size:15px;font-weight:500;color:var(--cc-text);line-height:1.2;margin:0;transition:color var(--cc-t) var(--cc-ease);}
.st-key-topnav [data-testid="stPageLink-NavLink"]::after{content:"";position:absolute;left:14px;right:14px;bottom:3px;height:2px;border-radius:2px;background:var(--cc-brand);transform:scaleX(0);transform-origin:left;transition:transform .3s var(--cc-ease);}
.st-key-topnav [data-testid="stPageLink-NavLink"]:hover{background:var(--cc-soft) !important;}
.st-key-topnav [data-testid="stPageLink-NavLink"]:hover::after{transform:scaleX(.5);}
.st-key-topnav [data-testid="stPageLink-NavLink"][aria-current="page"]::after{transform:scaleX(1);}
.st-key-topnav [data-testid="stPageLink-NavLink"][aria-current="page"] p{font-weight:700;color:var(--cc-brand);}
.st-key-topnav .stButton button{min-height:42px;padding:0 20px;white-space:nowrap;}
.cc-logo{display:flex;align-items:center;gap:10px;white-space:nowrap;}
.cc-logo-name{font-size:19px;font-weight:800;letter-spacing:.03em;color:var(--cc-text);}
.st-key-topnav>[data-testid="stLayoutWrapper"]:has(>.st-key-navlinks){flex:1 1 0;min-width:0;width:auto !important;}
@media (max-width:1060px){.st-key-topnav>[data-testid="stLayoutWrapper"]:has(>.st-key-navlinks){order:3;flex:1 1 100%;}.st-key-navlinks{justify-content:flex-start;overflow-x:auto;scrollbar-width:none;padding-bottom:2px;}}
@media (max-width:900px){.st-key-card [data-testid="stHorizontalBlock"]:has(.st-key-sidepanel){flex-wrap:wrap;}.st-key-card [data-testid="stHorizontalBlock"]:has(.st-key-sidepanel)>[data-testid="stColumn"]{flex:1 1 100% !important;min-width:100% !important;}}
@media (max-width:640px){.st-key-topnav{padding:10px 12px;border-radius:14px;}.cc-logo-name{font-size:16px;}.st-key-topnav .stButton button{padding:0 14px;font-size:14px;}}
.st-key-jshost{position:absolute !important;width:0;height:0;overflow:hidden;margin:0;padding:0;}

/* ================= buttons ================= */
.stButton button,.stDownloadButton button,[data-testid="stFormSubmitButton"] button{min-height:46px;border-radius:12px;font-weight:600;padding:0 22px;}
.stButton button[kind="secondary"],.stDownloadButton button,[data-testid="stFormSubmitButton"] button[kind="secondaryFormSubmit"]{background:#fff;border:1.5px solid #E4D6C3;color:var(--cc-text);}
.stButton button[kind="secondary"]:hover,.stDownloadButton button:hover,[data-testid="stFormSubmitButton"] button[kind="secondaryFormSubmit"]:hover{border-color:var(--cc-brand);background:var(--cc-soft);color:var(--cc-hover);transform:translateY(-1px);}
.stButton button[kind="primary"],[data-testid="stFormSubmitButton"] button[kind="primaryFormSubmit"]{background:var(--cc-brand);border:1.5px solid var(--cc-brand);color:#fff;box-shadow:0 4px 12px rgba(194,87,12,.25);}
.stButton button[kind="primary"]:hover,[data-testid="stFormSubmitButton"] button[kind="primaryFormSubmit"]:hover{background:var(--cc-hover);border-color:var(--cc-hover);color:#fff;transform:translateY(-1px);box-shadow:0 8px 18px rgba(194,87,12,.32);}
.stButton button:active,[data-testid="stFormSubmitButton"] button:active{transform:translateY(0) scale(.985);}
.stButton button[kind="tertiary"]{border:0;background:transparent;color:var(--cc-text2);}
.stButton button[kind="tertiary"]:hover{background:var(--cc-soft);color:var(--cc-hover);}

/* ================= inputs ================= */
[data-testid="stWidgetLabel"] p{font-size:14px;font-weight:600;color:var(--cc-text);margin-bottom:2px;}
[data-testid="stNumberInputContainer"],[data-testid="stTextInputRootElement"],[data-testid="stSelectbox"] [role="group"]{background:#fff !important;border:1.5px solid #E4D6C3 !important;border-radius:12px !important;min-height:48px;box-shadow:none;overflow:hidden;
  transition:border-color var(--cc-t) var(--cc-ease),box-shadow var(--cc-t) var(--cc-ease);}
[data-testid="stNumberInputContainer"]:hover,[data-testid="stTextInputRootElement"]:hover,[data-testid="stSelectbox"] [role="group"]:hover{border-color:#D2B48E !important;}
[data-testid="stNumberInputContainer"]:focus-within,[data-testid="stTextInputRootElement"]:focus-within,[data-testid="stSelectbox"] [role="group"]:focus-within{border-color:var(--cc-brand) !important;box-shadow:0 0 0 4px rgba(194,87,12,.14) !important;}
[data-testid="stNumberInputContainer"] input,[data-testid="stTextInputRootElement"] input,[data-testid="stSelectbox"] input{background:transparent !important;border:0 !important;box-shadow:none !important;outline:none !important;font-size:15px;color:var(--cc-text);padding-left:14px;}
[data-testid="stNumberInputContainer"] button,[data-testid="stSelectbox"] button{background:transparent !important;border:0 !important;border-left:0 !important;color:var(--cc-text2);}
[data-testid="stNumberInputContainer"] button:hover,[data-testid="stSelectbox"] button:hover{background:var(--cc-soft) !important;color:var(--cc-brand);}
[data-testid="stSelectbox"] svg{transition:transform var(--cc-t) var(--cc-ease);}
[data-testid="stSelectbox"] [aria-expanded="true"]~button svg,[data-testid="stSelectbox"] input[aria-expanded="true"]+button svg{transform:rotate(180deg);}

/* ================= dropdown menu ================= */
[data-testid="stSelectboxVirtualDropdown"]{background:#fff !important;border:1px solid var(--cc-border) !important;border-radius:14px !important;padding:6px !important;box-shadow:0 16px 40px rgba(60,40,10,.18) !important;animation:cc-fade .22s var(--cc-ease) both;}
[data-testid="stSelectboxVirtualDropdown"] [role="option"]{border-radius:10px;padding:11px 14px;margin:2px 0;font-size:15px;color:var(--cc-text);cursor:pointer;}
[data-testid="stSelectboxVirtualDropdown"] [role="option"]:hover,[data-testid="stSelectboxVirtualDropdown"] [role="option"][data-focused="true"],[data-testid="stSelectboxVirtualDropdown"] [role="option"][data-hovered="true"]{background:var(--cc-soft) !important;color:var(--cc-hover);}
[data-testid="stSelectboxVirtualDropdown"] [role="option"][aria-selected="true"]{background:#FBE3C6 !important;font-weight:700;color:var(--cc-hover);}
[data-testid="stSelectboxVirtualDropdown"] ul{padding:0;}

/* ================= expanders / tabs / cards ================= */
[data-testid="stExpander"]{background:#fff;border:1px solid var(--cc-border);border-radius:14px;overflow:hidden;box-shadow:none;transition:border-color var(--cc-t) var(--cc-ease),box-shadow var(--cc-t) var(--cc-ease);}
[data-testid="stExpander"]:hover{border-color:#D8C3A6;}
[data-testid="stExpander"] details{border:0 !important;background:transparent !important;}
[data-testid="stExpander"] summary{padding:12px 16px;border-radius:0;font-weight:600;}
[data-testid="stExpander"] summary:hover{background:var(--cc-soft);}
[data-testid="stExpander"] summary svg{transition:transform .25s var(--cc-ease);}
[data-testid="stExpander"] details[open]>summary svg{transform:rotate(0deg);}
[data-testid="stExpander"] details>div{animation:cc-in .28s var(--cc-ease) both;}
details::details-content{transition:content-visibility .28s allow-discrete,height .28s var(--cc-ease),opacity .28s var(--cc-ease);height:0;opacity:0;overflow:clip;}
details[open]::details-content{height:auto;opacity:1;}
@supports (interpolate-size:allow-keywords){:root{interpolate-size:allow-keywords;}}
[data-testid="stTabs"] [role="tab"]{transition:color var(--cc-t) var(--cc-ease),background-color var(--cc-t) var(--cc-ease);}
[data-testid="stTabs"] [role="tab"]:hover{background:var(--cc-soft);}
[data-testid="stVerticalBlockBorderWrapper"]:hover{box-shadow:0 6px 20px rgba(80,50,10,.08);}
[data-testid="stSlider"] [role="slider"]{transition:box-shadow var(--cc-t) var(--cc-ease),transform var(--cc-t) var(--cc-ease);}
[data-testid="stSlider"] [role="slider"]:hover{transform:scale(1.12);}
</style>
"""


def inject_css() -> None:
    css = _CSS
    for k, v in TOKENS.items():
        css = css.replace(f"@@{k}@@", v)
    if (S.ROOT / "static" / "hero.jpg").exists():  # optional user-supplied photo
        css += '<style>:root{--cc-hero:url("app/static/hero.jpg");}</style>'
    st.html(css)
