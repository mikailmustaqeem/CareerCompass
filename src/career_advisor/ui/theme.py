"""Design tokens and scoped CSS for Career Compass (warm orange/cream, top navigation)."""
import streamlit as st

from .. import schema as S

TOKENS = {
    "canvas": "#F7F8FC", "surface": "#FFFFFF", "surface_muted": "#F3F4F8", "text_primary": "#111827",
    "text_secondary": "#4B5563", "text_muted": "#6B7280", "border": "#E5E7EB", "brand": "#5853F8",
    "brand_hover": "#5145E5", "brand_soft": "#EEEDFE", "error": "#B91C1C",
}

_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@400;500;600;700&display=swap');
:root{--cc-brand:@@brand@@;--cc-hover:@@brand_hover@@;--cc-soft:@@brand_soft@@;--cc-border:@@border@@;--cc-text:@@text_primary@@;--cc-text2:@@text_secondary@@;--cc-muted:@@text_muted@@;--cc-muted-bg:@@surface_muted@@;}
[data-testid="stHeader"]{display:none !important;}
html,body,.stApp{font-family:'Inter',sans-serif;}
[data-testid="stMainBlockContainer"] h1,[data-testid="stMainBlockContainer"] h2,[data-testid="stMainBlockContainer"] h3,h4{font-family:'Outfit',sans-serif !important;font-weight:600 !important;}
[data-testid="stMainBlockContainer"]{max-width:none;width:100%;padding:12px clamp(12px,2.2vw,44px) 56px;margin:0;}
@media (max-width:767px){
  [data-testid="stMainBlockContainer"] h1{font-size:30px !important;line-height:38px !important;}}
[data-testid="stMainBlockContainer"] h1{font-size:32px;line-height:40px;font-weight:800;color:var(--cc-text);padding-top:0;}
[data-testid="stMainBlockContainer"] h2{font-size:22px;line-height:30px;font-weight:700;}
[data-testid="stMainBlockContainer"] h3{font-size:18px;line-height:26px;font-weight:700;}
[data-testid="stVerticalBlockBorderWrapper"]{border-radius:16px;background:#fff;box-shadow:0 1px 3px rgba(88,83,248,.06);}
[data-testid="stMetricValue"]{font-variant-numeric:tabular-nums;}
:focus-visible{outline:3px solid var(--cc-brand) !important;outline-offset:2px;}
/* ---- hero ---- */
.ic-ac{-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M22 10 12 5 2 10l10 5 10-5zM6 12v5c3 2.5 9 2.5 12 0v-5'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M22 10 12 5 2 10l10 5 10-5zM6 12v5c3 2.5 9 2.5 12 0v-5'/%3E%3C/svg%3E") center/contain no-repeat;background:currentColor;display:inline-block;width:20px;height:20px;}
.ic-sk{-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M13 2 3 14h9l-1 8 10-12h-9l1-8z'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M13 2 3 14h9l-1 8 10-12h-9l1-8z'/%3E%3C/svg%3E") center/contain no-repeat;background:currentColor;display:inline-block;width:20px;height:20px;}
.ic-in{-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1.1L12 21l7.8-7.5 1-1.1a5.5 5.5 0 0 0 0-7.8z'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1.1L12 21l7.8-7.5 1-1.1a5.5 5.5 0 0 0 0-7.8z'/%3E%3C/svg%3E") center/contain no-repeat;background:currentColor;display:inline-block;width:20px;height:20px;}
.ic-nx{-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M20 6 9 17l-5-5'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M20 6 9 17l-5-5'/%3E%3C/svg%3E") center/contain no-repeat;background:currentColor;display:inline-block;width:20px;height:20px;}
.ic-logo{-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cpath d='m16 8-2.5 5.5L8 16l2.5-5.5z'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cpath d='m16 8-2.5 5.5L8 16l2.5-5.5z'/%3E%3C/svg%3E") center/contain no-repeat;background:currentColor;display:inline-block;width:20px;height:20px;}
.st-key-hero{border-radius:20px;padding:28px 32px 60px;color:#fff;overflow:hidden;position:relative;background:radial-gradient(circle at 85% 10%,rgba(255,255,255,.2),transparent 34%),linear-gradient(120deg,#5145E5,#6355F7);}
.st-key-hero h1,.st-key-hero p{color:#fff !important;position:relative;}
.st-key-hero h1{font-size:30px !important;line-height:38px !important;}
.cc-eyebrow2{font-size:11px;font-weight:700;letter-spacing:.14em;color:#5853F8;margin:0 0 6px;}
.cc-greet{font-family:'Outfit',sans-serif;font-size:36px;font-weight:600;line-height:1.15;color:#111827;margin:0;}
.cc-sub{font-size:14px;color:#6B7280;margin:6px 0 0;}
.cc-stats{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin:22px 0 4px;}
.cc-stat{background:#fff;border:1px solid #E5E7EB;border-radius:16px;padding:18px;display:flex;align-items:center;gap:14px;transition:transform .2s ease-in-out,box-shadow .2s ease-in-out;}
.cc-stat:hover{transform:translateY(-3px);box-shadow:0 8px 24px rgba(88,83,248,.10);}
.cc-stat .ico{width:48px;height:48px;border-radius:12px;display:flex;align-items:center;justify-content:center;flex:none;}
.cc-stat .l{font-size:12px;color:#6B7280;}.cc-stat .v{font-family:'Outfit',sans-serif;font-size:28px;font-weight:600;line-height:1.1;color:#111827;}
.cc-stat .n{font-size:11px;color:#16A34A;font-weight:600;}.cc-stat .n.m{color:#9CA3AF;}
.cc-i1{background:#EEEDFE;color:#5853F8}.cc-i2{background:#E0F2FE;color:#0284C7}.cc-i3{background:#DCFCE7;color:#16A34A}.cc-i4{background:#FEF3C7;color:#D97706}
.st-key-coach{background:radial-gradient(circle at 85% 0%,rgba(255,255,255,.2),transparent 40%),linear-gradient(135deg,#5145E5,#6D5FF5);border-radius:20px;padding:24px;color:#fff;box-shadow:0 12px 30px rgba(88,83,248,.25);}
.st-key-coach p,.st-key-coach h3,.st-key-coach h4,.st-key-coach span{color:#fff !important;}
.st-key-coach h3{font-size:24px !important;margin:4px 0 8px !important;}
.cc-coach-eyebrow{font-size:11px;font-weight:700;letter-spacing:.14em;opacity:.85;}
.st-key-coach .stButton button{background:#fff !important;color:#5145E5 !important;border:0;font-weight:700;}
.st-key-coach .stButton button p{color:#5145E5 !important;}
.cc-actionbox{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.2);border-radius:14px;padding:14px;margin:14px 0;font-size:14px;}
.cc-actionbox small{display:block;opacity:.8;font-size:11px;letter-spacing:.08em;font-weight:700;margin-bottom:4px;}
.cc-panelhead{font-family:'Outfit',sans-serif;font-size:18px;font-weight:600;color:#111827;margin:0;}.cc-panelsub{font-size:12px;color:#9CA3AF;margin:2px 0 10px;}
.cc-chip2{display:inline-block;background:#DCFCE7;color:#15803D;border-radius:999px;font-size:12px;font-weight:600;padding:4px 10px;white-space:nowrap;}
.cc-avatar{width:44px;height:44px;border-radius:12px;background:#EEEDFE;color:#5853F8;display:flex;align-items:center;justify-content:center;}
.cc-skill{display:flex;justify-content:space-between;align-items:center;padding:10px 0;border-bottom:1px solid #F0F1F5;font-size:14px;}
.cc-dots{letter-spacing:3px;color:#5853F8;}.cc-dots i{color:#E0DDFC;font-style:normal;}
.cc-empty{border:1px dashed #C7C5FF;border-radius:14px;padding:22px;color:#6B7280;background:#fff;font-size:14px;}
@media (max-width:1100px){.cc-stats{grid-template-columns:repeat(2,1fr);}}@media (max-width:600px){.cc-stats{grid-template-columns:1fr;}.cc-greet{font-size:28px;}}
/* sidebar + top bar */
[data-testid="stSidebar"]{background:#fff;border-right:1px solid #E5E7EB;width:250px !important;min-width:250px !important;}
.cc-logo{display:flex;align-items:center;gap:10px;padding:6px 4px 14px;}.cc-logo .ic-logo{width:32px;height:32px;background:#5853F8;}
.cc-logo-name{font-family:'Outfit',sans-serif;font-size:20px;font-weight:700;color:#111827;}
.cc-side-cat{font-size:11px;font-weight:600;letter-spacing:.12em;color:#9CA3AF;margin:20px 6px 6px;}
[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"]{border-radius:12px;min-height:44px;padding:0 12px;transition:background .2s ease-in-out;}
[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"] p{font-size:14px;font-weight:500;color:#111827;}
[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"]:hover{background:#F3F4F8;}
[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"][aria-current="page"]{background:#5853F8;box-shadow:0 6px 16px rgba(88,83,248,.3);}
[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"][aria-current="page"] *{color:#fff !important;font-weight:600;}
.cc-side-foot{margin:22px 6px 6px;padding-top:12px;border-top:1px solid #E5E7EB;font-size:12px;color:#6B7280;line-height:1.5;}
.st-key-topbar{background:#fff;border-bottom:1px solid #E5E7EB;border-radius:0;padding:12px 4px;margin-bottom:6px;}
.cc-tb-title{font-family:'Outfit',sans-serif;font-size:16px;font-weight:600;color:#111827;line-height:1.2;}.cc-tb-sub{font-size:12px;color:#9CA3AF;}
.st-key-topbar .stButton button{background:#111827 !important;color:#fff !important;border:0;min-height:42px;padding:0 18px;}
.st-key-topbar .stButton button p{color:#fff !important;}
.st-key-card{position:relative;z-index:2;background:#fff;border-radius:20px;padding:24px 28px;margin-top:-32px;box-shadow:0 12px 32px rgba(17,24,39,.14);}
.st-key-card [data-testid="stForm"] [data-testid="stColumn"]:last-child [data-testid="stVerticalBlock"]{align-items:flex-end;}
.st-key-card [data-testid="stForm"]{border:0;padding:0;background:transparent;}
.st-key-card h2{font-size:28px !important;line-height:36px !important;font-weight:800;}
.st-key-card [data-testid="stVerticalBlockBorderWrapper"]{box-shadow:none;}
.st-key-sidepanel{background:var(--cc-soft);border-radius:16px;padding:20px 22px;}
.st-key-sidepanel h3{font-size:22px !important;font-weight:800;}
.cc-eyebrow{font-size:13px;letter-spacing:.08em;font-weight:700;color:var(--cc-brand);margin:0 0 4px 0;}
.cc-chips{display:flex;flex-wrap:wrap;gap:8px;margin:4px 0 8px 0;}
.cc-chip{display:inline-block;padding:4px 12px;border-radius:999px;background:var(--cc-soft);border:1px solid var(--cc-border);color:#3B34B8;font-size:14px;line-height:20px;}
.cc-badge{display:inline-block;padding:4px 10px;border-radius:999px;background:var(--cc-muted-bg);border:1px solid var(--cc-border);color:var(--cc-text);font-size:13px;}
.cc-rank{font-size:13px;font-weight:700;color:var(--cc-brand);letter-spacing:.04em;text-transform:uppercase;}
.cc-next{display:flex;gap:14px;align-items:center;margin:14px 0;}
.cc-next-ico{flex:none;width:48px;height:48px;border-radius:12px;background:#E0DDFC;display:flex;align-items:center;justify-content:center;}
.cc-next-ico svg{width:26px;height:26px;fill:var(--cc-brand);}
.cc-eyebrow-step{font-size:13px;letter-spacing:.1em;font-weight:700;color:var(--cc-brand);margin:0 0 6px;}
.cc-journey{list-style:none;padding:0;margin:18px 0 6px;border-top:1px solid #E5E7EB;}
.cc-journey li{display:flex;align-items:center;gap:10px;padding:10px 0;font-size:15px;color:var(--cc-text2);border-bottom:1px solid #E5E7EB;}
.cc-journey li.is-current{color:var(--cc-text);font-weight:700;}
.cc-journey .dot{width:22px;height:22px;border-radius:50%;border:2px solid #C7C5FF;display:flex;align-items:center;justify-content:center;font-size:12px;flex:none;}
.cc-journey li.is-current .dot{border-color:var(--cc-brand);background:var(--cc-brand);color:#fff;}
.cc-journey li.is-done .dot{border-color:var(--cc-brand);color:var(--cc-brand);}
.cc-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);}
.cc-ring-wrap{display:flex;align-items:center;gap:12px;justify-content:flex-end;}
.cc-ring{width:76px;height:76px;border-radius:50%;display:flex;align-items:center;justify-content:center;position:relative;flex:none;}
.cc-ring::before{content:"";position:absolute;inset:8px;border-radius:50%;background:#fff;}
.cc-ring span{position:relative;font-weight:800;font-size:16px;font-variant-numeric:tabular-nums;color:var(--cc-text);}
.cc-ring-label{font-size:12px;color:var(--cc-muted);line-height:1.3;max-width:80px;}
[data-testid="stButtonGroup"] [role="radiogroup"]{flex-wrap:wrap !important;gap:8px !important;}
[data-testid="stButtonGroup"] button[role="radio"],[data-testid="stButtonGroup"] button[data-variant="pills"][aria-pressed]{border-radius:999px !important;min-height:42px;padding:0 18px;border:1.5px solid #E5E7EB !important;background:#fff !important;color:var(--cc-text) !important;font-size:15px;}
[data-testid="stButtonGroup"] button[role="radio"]:hover,[data-testid="stButtonGroup"] button[data-variant="pills"][aria-pressed]:hover{border-color:var(--cc-brand) !important;background:var(--cc-soft) !important;transform:translateY(-1px);}
[data-testid="stButtonGroup"] button[role="radio"][aria-checked="true"],[data-testid="stButtonGroup"] button[data-variant="pills"][aria-pressed="true"]{background:var(--cc-brand) !important;border-color:var(--cc-brand) !important;color:#fff !important;box-shadow:0 4px 12px rgba(88,83,248,.25);}
[data-testid="stButtonGroup"] button[role="radio"][aria-checked="true"],[data-testid="stButtonGroup"] button[data-variant="pills"][aria-pressed="true"] p{color:#fff !important;}
:is(.st-key-hero,.st-key-herotall) button{white-space:nowrap;padding:0 30px;min-height:52px;}
:is(.st-key-hero,.st-key-herotall) button p{max-width:none !important;font-size:16px !important;color:#fff !important;}
.cc-journey{padding-left:0 !important;margin-left:0 !important;}
.cc-err{color:@@error@@;font-size:14px;line-height:20px;margin:-8px 0 8px 0;}
.cc-num{font-size:28px;font-weight:700;font-variant-numeric:tabular-nums;color:var(--cc-text);}
.cc-ico-tune{-webkit-mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M3 17v2h6v-2H3zM3 5v2h10V5H3zm10 16v-2h8v-2h-8v-2h-2v6h2zM7 9v2H3v2h4v2h2V9H7zm14 4v-2H11v2h10zm-6-4h2V7h4V5h-4V3h-2v6z'/%3E%3C/svg%3E");mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M3 17v2h6v-2H3zM3 5v2h10V5H3zm10 16v-2h8v-2h-8v-2h-2v6h2zM7 9v2H3v2h4v2h2V9H7zm14 4v-2H11v2h10zm-6-4h2V7h4V5h-4V3h-2v6z'/%3E%3C/svg%3E");}
.cc-ico-heart{-webkit-mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z'/%3E%3C/svg%3E");mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z'/%3E%3C/svg%3E");}
.cc-ico-work{-webkit-mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M20 6h-4V4c0-1.11-.89-2-2-2h-4c-1.11 0-2 .89-2 2v2H4c-1.11 0-1.99.89-1.99 2L2 19c0 1.11.89 2 2 2h16c1.11 0 2-.89 2-2V8c0-1.11-.89-2-2-2zm-6 0h-4V4h4v2z'/%3E%3C/svg%3E");mask-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M20 6h-4V4c0-1.11-.89-2-2-2h-4c-1.11 0-2 .89-2 2v2H4c-1.11 0-1.99.89-1.99 2L2 19c0 1.11.89 2 2 2h16c1.11 0 2-.89 2-2V8c0-1.11-.89-2-2-2zm-6 0h-4V4h4v2z'/%3E%3C/svg%3E");}

.cc-ico{display:inline-block;width:26px;height:26px;background:var(--cc-brand);-webkit-mask-size:contain;mask-size:contain;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat;-webkit-mask-position:center;mask-position:center;}
.cc-notice{background:var(--cc-soft);border:1px solid var(--cc-border);border-radius:12px;padding:12px 16px;color:var(--cc-text);font-size:15px;margin:8px 0;}
/* ================= motion system ================= */
:root{--cc-ease:cubic-bezier(.4,0,.2,1);--cc-t:.22s;}
@keyframes cc-in{from{opacity:0;transform:translateY(10px);}to{opacity:1;transform:none;}}
@keyframes cc-pop{from{opacity:0;transform:translateY(-6px) scale(.98);}to{opacity:1;transform:none;}}
@keyframes cc-fade{from{opacity:0;}to{opacity:1;}}
/* page / content entrance: new elements ease in (runs on route changes and when results appear) */
[data-testid="stMainBlockContainer"] .stElementContainer,[data-testid="stMainBlockContainer"] [data-testid="stExpander"]{animation:cc-in .38s var(--cc-ease) both;}
.stAppViewContainer{animation:cc-fade .3s var(--cc-ease) both;}
button,a,input,[role="combobox"],[role="option"],summary,[data-testid="stVerticalBlockBorderWrapper"]{transition:background-color var(--cc-t) var(--cc-ease),border-color var(--cc-t) var(--cc-ease),color var(--cc-t) var(--cc-ease),box-shadow var(--cc-t) var(--cc-ease),transform var(--cc-t) var(--cc-ease),opacity var(--cc-t) var(--cc-ease);}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.001ms !important;animation-delay:0s !important;transition-duration:.001ms !important;scroll-behavior:auto !important;}}

/* ================= top navigation ================= */
  transition:transform .4s var(--cc-ease),opacity .3s var(--cc-ease),box-shadow .3s var(--cc-ease);will-change:transform;}
@media (max-width:900px){.st-key-card [data-testid="stHorizontalBlock"]:has(.st-key-sidepanel){flex-wrap:wrap;}.st-key-card [data-testid="stHorizontalBlock"]:has(.st-key-sidepanel)>[data-testid="stColumn"]{flex:1 1 100% !important;min-width:100% !important;}}

/* ================= buttons ================= */
.stButton button,.stDownloadButton button,[data-testid="stFormSubmitButton"] button{min-height:46px;border-radius:12px;font-weight:600;padding:0 22px;}
.stButton button[kind="secondary"],.stDownloadButton button,[data-testid="stFormSubmitButton"] button[kind="secondaryFormSubmit"]{background:#fff;border:1.5px solid #E5E7EB;color:var(--cc-text);}
.stButton button[kind="secondary"]:hover,.stDownloadButton button:hover,[data-testid="stFormSubmitButton"] button[kind="secondaryFormSubmit"]:hover{border-color:var(--cc-brand);background:var(--cc-soft);color:var(--cc-hover);transform:translateY(-1px);}
.stButton button[kind="primary"],[data-testid="stFormSubmitButton"] button[kind="primaryFormSubmit"]{background:var(--cc-brand);border:1.5px solid var(--cc-brand);color:#fff;box-shadow:0 4px 12px rgba(88,83,248,.25);}
.stButton button[kind="primary"]:hover,[data-testid="stFormSubmitButton"] button[kind="primaryFormSubmit"]:hover{background:var(--cc-hover);border-color:var(--cc-hover);color:#fff;transform:translateY(-1px);box-shadow:0 8px 18px rgba(88,83,248,.32);}
.stButton button:active,[data-testid="stFormSubmitButton"] button:active{transform:translateY(0) scale(.985);}
.stButton button[kind="tertiary"]{border:0;background:transparent;color:var(--cc-text2);}
.stButton button[kind="tertiary"]:hover{background:var(--cc-soft);color:var(--cc-hover);}

/* ================= inputs ================= */
[data-testid="stWidgetLabel"] p{font-size:14px;font-weight:600;color:var(--cc-text);margin-bottom:2px;}
[data-testid="stNumberInputContainer"],[data-testid="stTextInputRootElement"],[data-testid="stSelectbox"] [role="group"]{background:#fff !important;border:1.5px solid #E5E7EB !important;border-radius:12px !important;min-height:48px;box-shadow:none;overflow:hidden;
  transition:border-color var(--cc-t) var(--cc-ease),box-shadow var(--cc-t) var(--cc-ease);}
[data-testid="stNumberInputContainer"]:hover,[data-testid="stTextInputRootElement"]:hover,[data-testid="stSelectbox"] [role="group"]:hover{border-color:#C7C5FF !important;}
[data-testid="stNumberInputContainer"]:focus-within,[data-testid="stTextInputRootElement"]:focus-within,[data-testid="stSelectbox"] [role="group"]:focus-within{border-color:var(--cc-brand) !important;box-shadow:0 0 0 4px rgba(88,83,248,.14) !important;}
[data-testid="stNumberInputContainer"] input,[data-testid="stTextInputRootElement"] input,[data-testid="stSelectbox"] input{background:transparent !important;border:0 !important;box-shadow:none !important;outline:none !important;font-size:15px;color:var(--cc-text);padding-left:14px;}
[data-testid="stNumberInputContainer"] button,[data-testid="stSelectbox"] button{background:transparent !important;border:0 !important;border-left:0 !important;color:var(--cc-text2);}
[data-testid="stNumberInputContainer"] button:hover,[data-testid="stSelectbox"] button:hover{background:var(--cc-soft) !important;color:var(--cc-brand);}
[data-testid="stSelectbox"] svg{transition:transform var(--cc-t) var(--cc-ease);}
[data-testid="stSelectbox"] [aria-expanded="true"]~button svg,[data-testid="stSelectbox"] input[aria-expanded="true"]+button svg{transform:rotate(180deg);}

/* ================= dropdown menu ================= */
[data-testid="stSelectboxVirtualDropdown"]{background:#fff !important;border:1px solid var(--cc-border) !important;border-radius:14px !important;padding:6px !important;box-shadow:0 16px 40px rgba(17,24,39,.18) !important;animation:cc-fade .22s var(--cc-ease) both;}
[data-testid="stSelectboxVirtualDropdown"] [role="option"]{border-radius:10px;padding:11px 14px;margin:2px 0;font-size:15px;color:var(--cc-text);cursor:pointer;}
[data-testid="stSelectboxVirtualDropdown"] [role="option"]:hover,[data-testid="stSelectboxVirtualDropdown"] [role="option"][data-focused="true"],[data-testid="stSelectboxVirtualDropdown"] [role="option"][data-hovered="true"]{background:var(--cc-soft) !important;color:var(--cc-hover);}
[data-testid="stSelectboxVirtualDropdown"] [role="option"][aria-selected="true"]{background:#E0DDFC !important;font-weight:700;color:var(--cc-hover);}
[data-testid="stSelectboxVirtualDropdown"] ul{padding:0;}

/* ================= expanders / tabs / cards ================= */
[data-testid="stExpander"]{background:#fff;border:1px solid var(--cc-border);border-radius:14px;overflow:hidden;box-shadow:none;transition:border-color var(--cc-t) var(--cc-ease),box-shadow var(--cc-t) var(--cc-ease);}
[data-testid="stExpander"]:hover{border-color:#C7C5FF;}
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
[data-testid="stVerticalBlockBorderWrapper"]:hover{box-shadow:0 6px 20px rgba(88,83,248,.08);}
[data-testid="stSlider"] [role="slider"]{transition:box-shadow var(--cc-t) var(--cc-ease),transform var(--cc-t) var(--cc-ease);}
[data-testid="stSlider"] [role="slider"]:hover{transform:scale(1.12);}
/* ---- layout polish ---- */
[data-testid="stSidebarHeader"],[data-testid="stSidebarCollapseButton"],[data-testid="stExpandSidebarButton"],[data-testid="stSidebarCollapsedControl"]{display:none !important;}
[data-testid="stSidebar"]{transform:none !important;visibility:visible !important;min-width:270px !important;width:270px !important;}
.cc-logo{white-space:nowrap;}.cc-logo-name{font-size:19px !important;white-space:nowrap;}
[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"] p{white-space:nowrap;}
[data-testid="stSidebar"]>div:first-child,[data-testid="stSidebarContent"]{height:100vh;overflow:hidden auto;}
[data-testid="stSidebarUserContent"]{padding:22px 16px 16px !important;}
.cc-logo{padding:2px 8px 18px;border-bottom:1px solid #E5E7EB;margin-bottom:6px;}
.cc-side-cat{margin:22px 10px 8px;}
[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"]{margin-bottom:4px;}
[data-testid="stLayoutWrapper"]:has(> .st-key-topbar){position:sticky;top:10px;z-index:1000;}
.st-key-topbar{background:rgba(255,255,255,.95);backdrop-filter:blur(8px);border:1px solid #E5E7EB;border-radius:16px;padding:14px 22px !important;margin:4px 0 22px;box-shadow:0 4px 18px rgba(17,24,39,.06);justify-content:space-between;animation:cc-drop .45s var(--cc-ease) both;}
.st-key-topbar>*{width:auto !important;}
[data-testid="stMainBlockContainer"]{padding-top:10px !important;}
[data-testid="stHorizontalBlock"]:has([class*="st-key-career_"]){align-items:stretch !important;}
[data-testid="stColumn"]:has([class*="st-key-career_"]){display:flex;}
[data-testid="stColumn"]:has([class*="st-key-career_"])>*,[data-testid="stColumn"]:has([class*="st-key-career_"]) [data-testid="stVerticalBlock"]:not([class*="st-key-career_"]){flex:1;width:100%;}
[data-testid="stColumn"]:has([class*="st-key-career_"]) [data-testid="stLayoutWrapper"],[data-testid="stColumn"]:has([class*="st-key-career_"]) [data-testid="stVerticalBlockBorderWrapper"]{height:100%;}
[class*="st-key-career_"]{display:flex;flex-direction:column;height:100%;}
[class*="st-key-career_"] .stButton{margin-top:auto;}
[data-testid="stVerticalBlockBorderWrapper"]:has([class*="st-key-career_"]):hover{transform:translateY(-4px);border-color:#C7C5FF;box-shadow:0 10px 26px rgba(88,83,248,.14);}
/* ---- motion ---- */
@keyframes cc-drop{from{opacity:0;transform:translateY(-14px);}to{opacity:1;transform:none;}}
@keyframes cc-slide{from{opacity:0;transform:translateX(-16px);}to{opacity:1;transform:none;}}
[data-testid="stSidebarUserContent"]>*{animation:cc-slide .5s var(--cc-ease) both;}
[data-testid="stSidebarUserContent"] .stElementContainer:nth-child(2){animation-delay:.04s}[data-testid="stSidebarUserContent"] .stElementContainer:nth-child(3){animation-delay:.08s}[data-testid="stSidebarUserContent"] .stElementContainer:nth-child(4){animation-delay:.12s}[data-testid="stSidebarUserContent"] .stElementContainer:nth-child(5){animation-delay:.16s}
[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"]{transition:background-color .25s var(--cc-ease),transform .25s var(--cc-ease),box-shadow .25s var(--cc-ease);}
[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"]:hover{transform:translateX(4px);}
.cc-stat{animation:cc-in .5s var(--cc-ease) both;}.cc-stat:nth-child(2){animation-delay:.07s}.cc-stat:nth-child(3){animation-delay:.14s}.cc-stat:nth-child(4){animation-delay:.21s}
.st-key-coach{animation:cc-in .55s var(--cc-ease) .1s both;transition:transform .3s var(--cc-ease),box-shadow .3s var(--cc-ease);}
.st-key-coach:hover{transform:translateY(-3px);box-shadow:0 18px 38px rgba(88,83,248,.32);}
.cc-skill,.cc-row,.cc-avatar,.cc-chip2,.cc-chip{transition:background-color .2s var(--cc-ease),transform .2s var(--cc-ease);}
.cc-skill:hover{background:#F7F8FC;}
.stButton button:active,[data-testid="stFormSubmitButton"] button:active{transform:scale(.97);}
.stButton button,[data-testid="stFormSubmitButton"] button{transition:background-color .22s var(--cc-ease),border-color .22s var(--cc-ease),box-shadow .22s var(--cc-ease),transform .22s var(--cc-ease);}
.stButton button:hover{transform:translateY(-1px);}
[data-testid="stVegaLiteChart"],[data-testid="stAltairChart"]{animation:cc-fade .7s var(--cc-ease) .15s both;}
@media (prefers-reduced-motion:reduce){*{animation:none !important;transition:none !important;}}
/* ---- round 7 fixes ---- */
html,body,.stApp,.stApp *:not([data-testid="stIconMaterial"]):not([translate="no"]):not([class*="material" i]):not(code):not(pre):not(code *):not(svg *):not(.material-symbols-rounded){font-family:'Outfit',sans-serif !important;}
[data-testid="stSidebarUserContent"]{padding:20px 12px 16px !important;}
.cc-brand{display:flex;align-items:center;gap:12px;padding:0 10px 18px;border-bottom:1px solid #E5E7EB;margin-bottom:4px;white-space:nowrap;}
.cc-brand-tile{width:40px;height:40px;border-radius:12px;background:linear-gradient(135deg,#5145E5,#7A6BFA);display:flex;align-items:center;justify-content:center;box-shadow:0 6px 14px rgba(88,83,248,.35);flex:none;}
.cc-brand-tile .ic-logo{background:#fff;width:22px;height:22px;}
.cc-brand-name{font-size:21px;font-weight:600;letter-spacing:-.01em;color:#111827;}
.cc-side-cat{margin:20px 10px 8px !important;}
[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"]{padding:0 12px !important;background:transparent !important;}
[data-testid="stSidebar"] [data-testid="stPageLink-NavLink"]:hover{background:#F3F4F8 !important;}
[class*="st-key-navactive_"] [data-testid="stPageLink-NavLink"]{background:#5853F8 !important;box-shadow:0 8px 18px rgba(88,83,248,.32);}
[class*="st-key-navactive_"] [data-testid="stPageLink-NavLink"] *{color:#fff !important;font-weight:600;}
/* dropdown: one highlight layer only */
[role="option"] [data-item-hl]{background:transparent !important;}
[role="option"]{border-radius:10px;transition:background-color .15s var(--cc-ease);}
[role="option"][data-focused="true"],[role="option"]:hover{background:#F3F4F8 !important;}
[role="option"][data-selected="true"]{background:#EEEDFE !important;color:#5145E5;font-weight:600;}
[role="option"][data-selected="true"][data-focused="true"],[role="option"][data-selected="true"]:hover{background:#E0DDFC !important;}
/* career detail */
.st-key-crumbs{margin-bottom:10px;}.st-key-crumbs button{padding:0 8px;min-height:34px;color:#5853F8 !important;}.st-key-crumbs button p{color:#5853F8 !important;font-weight:600;}
.cc-crumb{color:#6B7280;font-size:14px;}
.st-key-careerhero{border-radius:20px;padding:30px 34px;color:#fff;background:radial-gradient(circle at 88% 0%,rgba(255,255,255,.22),transparent 38%),linear-gradient(120deg,#5145E5,#6D5FF5);margin-bottom:18px;box-shadow:0 14px 32px rgba(88,83,248,.22);}
.st-key-careerhero h2,.st-key-careerhero p,.st-key-careerhero span{color:#fff !important;}
.st-key-careerhero h2{font-size:34px !important;margin:6px 0 8px !important;}
.cc-heroeyebrow{font-size:11px;font-weight:700;letter-spacing:.14em;opacity:.85;color:#fff;}
.cc-skillrow{display:flex;align-items:center;gap:10px;padding:11px 0;border-bottom:1px solid #F0F1F5;font-size:15px;}.cc-skillrow .ic-nx{background:#16A34A;width:18px;height:18px;}
.cc-stepitem{display:flex;gap:12px;align-items:flex-start;padding:12px 0;border-bottom:1px solid #F0F1F5;font-size:15px;line-height:1.45;}
.cc-stepitem .n{flex:none;width:28px;height:28px;border-radius:50%;background:#EEEDFE;color:#5853F8;font-weight:600;display:flex;align-items:center;justify-content:center;font-size:13px;}
.st-key-detail_skills,.st-key-detail_steps,.st-key-detail_next{min-height:300px;}
[data-testid="stVerticalBlockBorderWrapper"]:has(.st-key-detail_skills):hover,[data-testid="stVerticalBlockBorderWrapper"]:has(.st-key-detail_steps):hover{transform:translateY(-3px);}
.st-key-careerhero{animation:cc-in .5s var(--cc-ease) both;}
[class*="st-key-navactive_"] [data-testid="stSidebar"] [data-testid="stPageLink-NavLink"],[data-testid="stSidebar"] [class*="st-key-navactive_"] [data-testid="stPageLink-NavLink"]:hover,[data-testid="stSidebar"] [class*="st-key-navactive_"] [data-testid="stPageLink-NavLink"]:focus,[data-testid="stSidebar"] [class*="st-key-navactive_"] [data-testid="stPageLink-NavLink"]:active{background:#5853F8 !important;transform:none;}
[data-testid="stSidebar"] [class*="st-key-navactive_"] [data-testid="stPageLink-NavLink"]:hover *{color:#fff !important;}
/* ranking table */
.cc-rank-table{width:100%;border-collapse:separate;border-spacing:0 6px;}
.cc-rank-table th{font-size:11px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#9CA3AF;text-align:left;padding:0 10px 4px;}
.cc-rank-table td{padding:10px;background:#fff;font-size:15px;color:#111827;transition:background-color .2s var(--cc-ease);}
.cc-rank-table tr td:first-child{border-radius:10px 0 0 10px;}.cc-rank-table tr td:last-child{border-radius:0 10px 10px 0;}
.cc-rank-table tbody tr:hover td{background:#F7F8FC;}
.cc-rank-table td.r{width:34px;color:#6B7280;font-weight:600;}.cc-rank-table td.c{width:34%;font-weight:500;}
.cc-rank-table td.v{width:64px;text-align:right;font-weight:600;font-variant-numeric:tabular-nums;}
.cc-rank-table .track{height:10px;background:#EEEDFE;border-radius:999px;overflow:hidden;}
.cc-rank-table .fill{height:100%;background:#C7C5FF;border-radius:999px;transform-origin:left;animation:cc-grow .8s var(--cc-ease) both;}
.cc-rank-table tr.top td{background:#EEEDFE;}.cc-rank-table tr.top .fill{background:#5853F8;}.cc-rank-table tr.top td.c,.cc-rank-table tr.top td.v{color:#3B34B8;font-weight:700;}
@keyframes cc-grow{from{transform:scaleX(0);}to{transform:scaleX(1);}}
/* centred sidebar header + section titles */
.cc-brand{justify-content:center !important;padding:0 0 18px !important;}
.cc-side-cat{text-align:center;margin:22px 0 8px !important;position:relative;}
.cc-side-cat::before,.cc-side-cat::after{content:"";position:absolute;top:50%;width:26%;height:1px;background:#E5E7EB;}.cc-side-cat::before{left:0}.cc-side-cat::after{right:0}
/* job requirement chips */
.cc-reqhead{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#6B7280;margin:12px 0 6px;}.cc-reqhead span{font-weight:400;text-transform:none;letter-spacing:0;color:#9CA3AF;}
.cc-chip.ok{background:#DCFCE7;border-color:#BBF7D0;color:#15803D;}
.cc-chip.mid{background:#FEF3C7;border-color:#FDE68A;color:#B45309;}
.cc-chip.low{background:#F3F4F6;border-color:#E5E7EB;color:#6B7280;}
.cc-ring-note{font-size:11px;color:#6B7280;text-align:right;margin-top:4px;}
</style>
"""


# EXPLAIN: Inject the whole purple dashboard stylesheet (colours, fonts, layout, animations).
def inject_css() -> None:
    css = _CSS
    for k, v in TOKENS.items():
        css = css.replace(f"@@{k}@@", v)
    st.html(css)
