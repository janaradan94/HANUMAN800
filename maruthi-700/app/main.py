<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1">
<title>HANUMAN 800 — Main Markets</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600;700;800;900&display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/tesseract.js@5/dist/tesseract.min.js"></script>
<style>
  :root {
    --gold: #10b981;
    --gold-dark: #047857;
    --gold-light: #d1fae5;
    --ink: #0a1128;
    --muted: #52607a;
    --bg: #eef2ff;
    --card: #ffffff;
    --ok: #059669;
    --ok-bg: #a7f3d0;
    --bad: #e11d48;
    --bad-bg: #ffe4e6;
    --accent: #06b6d4;
    --surface-dark: #070d1f;
  }

  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; -webkit-tap-highlight-color: transparent; }

  body {
    font-family: 'Inter', system-ui, -apple-system, sans-serif;
    background: var(--surface-dark);
    color: var(--ink);
    min-height: 100vh;
    display: flex;
    justify-content: center;
  }

  .wrap {
    width: 100%;
    max-width: 420px;
    min-height: 100vh;
    background: var(--bg);
    position: relative;
    padding-bottom: 84px;
    box-shadow: 0 0 44px rgba(6, 182, 212, 0.22);
    overflow-x: hidden;
  }

  .hide { display: none !important; }

  /* AUTH */
  .auth {
    min-height: 100vh;
    padding: 28px 18px 40px;
    background: linear-gradient(160deg, var(--surface-dark) 0%, #0f172a 55%, #0f766e 100%);
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 18px;
  }
  .hero { text-align: center; color: #f8fafc; }
  .hero h1 { font-size: 30px; font-weight: 900; letter-spacing: 0.6px; }
  .hero p { margin-top: 4px; color: #99f6e4; font-size: 13px; font-weight: 700; text-transform: uppercase; letter-spacing: 1.2px; }
  .box { background: var(--card); border-radius: 20px; padding: 18px; box-shadow: 0 18px 40px rgba(0, 0, 0, 0.35); }
  .tabs { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; background: var(--bg); padding: 4px; border-radius: 12px; margin-bottom: 16px; }
  .tabs button { border: none; background: transparent; padding: 10px; border-radius: 9px; font-size: 13px; font-weight: 800; color: var(--muted); cursor: pointer; }
  .tabs button.on { background: var(--ink); color: #5eead4; }
  .auth form { display: flex; flex-direction: column; gap: 8px; }
  .auth label { font-size: 12px; font-weight: 800; color: var(--ink); margin-top: 4px; }
  .auth input { width: 100%; padding: 12px 13px; border-radius: 12px; border: 1.5px solid #cbd5e1; font-size: 14px; font-weight: 600; color: var(--ink); background: #fff; }
  .auth input:focus { outline: none; border-color: var(--gold); }
  .btn-gold {
    margin-top: 10px; width: 100%; border: none; border-radius: 12px; padding: 13px;
    font-size: 15px; font-weight: 900;
    background: linear-gradient(135deg, #0f766e 0%, #10b981 55%, #06b6d4 100%);
    color: #fff; cursor: pointer; box-shadow: 0 4px 14px rgba(16, 185, 129, 0.35);
  }

  /* HEADER */
  .top {
    position: sticky; top: 0; z-index: 20;
    background: linear-gradient(135deg, #0f766e 0%, #10b981 55%, #06b6d4 100%);
    padding: 12px 14px; display: flex; align-items: center; justify-content: space-between;
    box-shadow: 0 2px 12px rgba(15, 118, 110, 0.35);
  }
  .icon-btn { width: 38px; height: 38px; border-radius: 10px; border: none; background: rgba(10, 17, 40, 0.18); color: #f0fdfa; font-size: 20px; font-weight: 800; cursor: pointer; display: grid; place-items: center; position: relative; }
  .notif-dot { position: absolute; top: 5px; right: 5px; width: 9px; height: 9px; border-radius: 50%; background: #f43f5e; border: 1.5px solid #fff; }
  .brand { font-size: 19px; font-weight: 900; letter-spacing: 0.4px; color: #f8fafc; }
  .brand span { background: var(--ink); color: #5eead4; padding: 2px 7px; border-radius: 6px; margin-right: 4px; }
  .bal-pill { background: var(--ink); color: #99f6e4; font-size: 13px; font-weight: 800; padding: 7px 12px; border-radius: 999px; white-space: nowrap; border: 1px solid rgba(94, 234, 212, 0.35); }

  /* QUICK ACTIONS & TICKER */
  .qa-wrap { padding: 14px 12px 10px; background: linear-gradient(180deg, #0d9488 0%, #cbd5e1 45%, var(--bg) 100%); }
  .qa-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }
  .qa-btn { background: #fff; border: 1px solid #cbd5e1; border-radius: 14px; padding: 10px 4px; display: flex; flex-direction: column; align-items: center; gap: 5px; cursor: pointer; box-shadow: 0 4px 12px rgba(10, 17, 40, 0.08); text-decoration: none; }
  .qa-btn .circle { width: 36px; height: 36px; border-radius: 50%; background: linear-gradient(135deg, var(--ink) 0%, #1e293b 100%); color: #2dd4bf; display: grid; place-items: center; font-size: 16px; font-weight: 900; }
  .qa-btn.wa .circle { background: linear-gradient(135deg, #0f766e 0%, #10b981 100%); color: #fff; }
  .qa-btn span { font-size: 11px; font-weight: 800; color: var(--ink); white-space: nowrap; }

  .ticker-wrap { margin: 4px 16px 14px; background: linear-gradient(90deg, #0a1128 0%, #132247 100%); color: #ccfbf1; border-radius: 999px; padding: 8px 0; overflow: hidden; border: 1.5px solid #14b8a6; }
  .ticker-track { display: flex; width: max-content; animation: ticker-scroll 14s linear infinite; }
  .ticker-item { display: inline-flex; align-items: center; gap: 8px; padding-right: 32px; font-size: 13px; font-weight: 800; white-space: nowrap; }
  .ticker-dot { color: #2dd4bf; font-size: 15px; }
  @keyframes ticker-scroll { 0% { transform: translateX(0); } 100% { transform: translateX(-50%); } }

  .sec-tabs { margin: 0 16px 12px; display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
  .sec-tab { border: 1.5px solid #a5b4fc; background: #fff; color: var(--ink); font-size: 13px; font-weight: 800; padding: 10px 12px; border-radius: 999px; cursor: pointer; }
  .sec-tab.on { background: linear-gradient(135deg, var(--ink) 0%, #0f766e 100%); color: #5eead4; border-color: var(--ink); }

  /* MARKET CARDS */
  .markets { padding: 0 16px; display: flex; flex-direction: column; gap: 11px; }
  .mcard { background: var(--card); border-radius: 16px; padding: 13px 14px; border-left: 5px solid var(--ok); box-shadow: 0 3px 12px rgba(10, 17, 40, 0.07); cursor: pointer; }
  .mcard.closed { border-left-color: var(--bad); }
  .m-top { display: flex; justify-content: space-between; align-items: center; gap: 8px; }
  .m-name { font-size: 15px; font-weight: 900; color: var(--ink); display: flex; align-items: center; gap: 7px; flex-wrap: wrap; }
  .m-res { font-size: 17px; font-weight: 900; color: #0f172a; letter-spacing: 1px; margin-top: 4px; }

  .badge { display: inline-flex; align-items: center; gap: 5px; font-size: 10px; font-weight: 800; padding: 3px 8px; border-radius: 999px; background: var(--ok-bg); color: #065f46; text-transform: uppercase; }
  .badge.closed { background: var(--bad-bg); color: #9f1239; }
  .badge.close-only { background: #fef3c7; color: #92400e; }
  .pulse-dot { width: 7px; height: 7px; border-radius: 50%; background: var(--ok); animation: dot-blink 1.1s ease-in-out infinite; }
  .badge.closed .pulse-dot { background: var(--bad); }
  .badge.close-only .pulse-dot { background: #d97706; }
  @keyframes dot-blink { 0%, 100% { opacity: 1; } 50% { opacity: 0.25; } }

  .play-btn { border: none; border-radius: 999px; padding: 8px 14px; font-size: 12px; font-weight: 800; background: linear-gradient(135deg, #0f766e 0%, #10b981 55%, #06b6d4 100%); color: #f8fafc; cursor: pointer; white-space: nowrap; }
  .play-btn.closed { background: #e2e8f0; color: #64748b; }
  .m-times { margin-top: 9px; padding-top: 8px; border-top: 1px dashed #cbd5e1; font-size: 11.5px; font-weight: 700; color: #334155; display: flex; justify-content: space-between; gap: 8px; }

  .res-card { background: #fff; border-radius: 16px; padding: 13px 14px; border-left: 5px solid var(--accent); box-shadow: 0 3px 12px rgba(10, 17, 40, 0.07); }
  .res-head { display: flex; justify-content: space-between; align-items: center; }
  .res-digits { font-size: 18px; font-weight: 900; color: var(--ink); letter-spacing: 1.2px; margin: 6px 0 8px; }
  .res-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
  .res-pill { background: #ecfdf5; border: 1px solid #a7f3d0; border-radius: 10px; padding: 6px 10px; font-size: 11.5px; font-weight: 700; color: #065f46; }
  .res-pill b { display: block; color: var(--ink); font-size: 12.5px; margin-top: 2px; }

  /* SUBPAGES */
  .subhead { position: sticky; top: 0; z-index: 20; background: linear-gradient(135deg, #0f766e 0%, #10b981 55%, #06b6d4 100%); padding: 12px 14px; display: flex; align-items: center; gap: 10px; box-shadow: 0 2px 12px rgba(15, 118, 110, 0.3); }
  .back { width: 36px; height: 36px; border-radius: 50%; border: none; background: rgba(10, 17, 40, 0.18); color: #f0fdfa; font-size: 18px; font-weight: 900; cursor: pointer; }
  .subhead h2 { font-size: 16px; font-weight: 900; color: #f8fafc; flex: 1; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .pad { padding: 14px 16px; display: flex; flex-direction: column; gap: 12px; }

  .u-strip { background: linear-gradient(135deg, var(--ink) 0%, #1e293b 100%); color: #fff; border-radius: 14px; padding: 12px 14px; display: flex; justify-content: space-between; align-items: center; }
  .u-strip small { color: #94a3b8; font-size: 11px; display: block; }
  .u-strip span { color: #99f6e4; font-size: 12px; display: block; margin-top: 2px; }
  .amt-big { width: 100%; font-size: 24px; font-weight: 900; text-align: center; padding: 12px; border-radius: 14px; border: 2px solid #94a3b8; background: #fff; color: var(--ink); }
  .presets { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }
  .preset { padding: 10px 6px; border-radius: 12px; border: 1.5px solid #cbd5e1; background: #fff; font-size: 13px; font-weight: 800; color: var(--ink); cursor: pointer; }
  .preset.on { background: var(--gold-light); border-color: var(--gold); color: var(--gold-dark); }
  .card-box { background: #fff; border: 1px solid #cbd5e1; border-radius: 16px; padding: 14px; display: flex; flex-direction: column; gap: 9px; }
  .card-box input, .card-box select { width: 100%; padding: 11px 12px; border-radius: 10px; border: 1.5px solid #cbd5e1; font-size: 14px; font-weight: 700; color: var(--ink); background: #fff; }
  .utr-locked { background: #f1f5f9 !important; color: var(--ink); font-weight: 900; letter-spacing: 0.8px; cursor: not-allowed; }
  .ocr-status { font-size: 12px; font-weight: 700; color: var(--muted); }
  .ocr-status.err { color: var(--bad); }
  .ocr-status.ok { color: var(--ok); }
  .qr-box { text-align: center; }
  .qr-box img { width: 200px; height: 200px; object-fit: contain; border-radius: 12px; background: #fff; margin: 0 auto; display: block; }
  .hist-item { background: #fff; border: 1px solid #cbd5e1; border-radius: 12px; padding: 10px 12px; display: flex; justify-content: space-between; align-items: center; font-size: 13px; gap: 8px; }
  .hist-item small { color: var(--muted); display: block; }

  /* 22 GAME TYPE VERTICAL LIST */
  .glist { display: flex; flex-direction: column; gap: 10px; }
  .glist-row {
    width: 100%; background: #fff; border: 1px solid #cbd5e1; border-radius: 16px;
    padding: 12px 14px; display: flex; align-items: center; gap: 12px;
    box-shadow: 0 3px 10px rgba(10, 17, 40, 0.05); cursor: pointer; text-align: left;
  }
  .glist-row:active { background: var(--gold-light); }
  .glist-ico {
    width: 40px; height: 40px; border-radius: 11px; flex-shrink: 0;
    background: var(--gold-light); color: var(--gold-dark);
    display: grid; place-items: center; font-size: 14px; font-weight: 900;
  }
  .glist-txt { flex: 1; }
  .glist-txt b { display: block; font-size: 14.5px; font-weight: 800; color: var(--ink); }
  .glist-arr {
    width: 28px; height: 28px; border-radius: 50%; background: var(--gold-light);
    color: var(--gold-dark); display: grid; place-items: center; font-weight: 900; font-size: 15px;
  }

  /* DEDICATED GAMEPLAY SCREEN */
  .play-top-card {
    background: linear-gradient(135deg, #0f766e 0%, #10b981 100%);
    border-radius: 16px; padding: 13px 14px; color: #fff;
    display: flex; flex-direction: column; gap: 8px;
  }
  .play-top-card label { font-size: 12.5px; font-weight: 800; }
  .play-top-card select {
    width: 100%; padding: 11px 12px; border-radius: 12px; border: none;
    background: #fff; color: var(--ink); font-size: 14px; font-weight: 800;
  }
  .open-banner-row {
    background: #fff; border: 1px solid #cbd5e1; border-radius: 14px; padding: 10px 12px;
    display: flex; align-items: center; gap: 10px; font-size: 12px; font-weight: 800; color: var(--ink);
  }
  .open-pill { background: var(--ok); color: #fff; padding: 4px 10px; border-radius: 999px; font-size: 10.5px; font-weight: 900; white-space: nowrap; }

  .entry-card {
    background: linear-gradient(135deg, #0f766e 0%, #10b981 100%);
    border-radius: 16px; padding: 13px; color: #fff;
    display: grid; grid-template-columns: 1fr 1fr; gap: 10px;
  }
  .entry-card label { font-size: 12px; font-weight: 800; display: block; margin-bottom: 5px; }
  .entry-card input {
    width: 100%; padding: 11px 10px; border-radius: 12px; border: none;
    background: #fff; color: var(--ink); font-size: 13.5px; font-weight: 800;
  }
  .add-more-wrap { display: flex; justify-content: flex-end; }
  .btn-add-more {
    border: none; border-radius: 12px; padding: 11px 22px; font-size: 14px; font-weight: 900;
    background: linear-gradient(135deg, #0f766e 0%, #10b981 55%, #06b6d4 100%); color: #fff; cursor: pointer;
    box-shadow: 0 4px 12px rgba(16, 185, 129, 0.3);
  }

  /* SINGLE DIGIT GRID */
  .sd-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 9px; }
  .sd-cell {
    display: flex; align-items: stretch; border-radius: 11px; overflow: hidden;
    border: 1.5px solid #a7f3d0; background: #fff;
  }
  .sd-num {
    width: 38px; flex-shrink: 0; background: linear-gradient(135deg, #0f766e 0%, #10b981 100%);
    color: #fff; font-size: 15px; font-weight: 900; display: grid; place-items: center;
  }
  .sd-cell input {
    width: 100%; border: none; padding: 10px 8px; font-size: 13px; font-weight: 800;
    color: var(--ink); background: #fff; outline: none;
  }

  .empty-bids-box {
    background: #fff; border: 1px dashed #cbd5e1; border-radius: 16px;
    padding: 26px 16px; text-align: center; color: var(--muted);
  }
  .empty-bids-box b { display: block; color: var(--ink); font-size: 14px; margin-bottom: 4px; }
  .empty-bids-box small { font-size: 11.5px; }

  .play-bottom-bar {
    position: sticky; bottom: 68px; z-index: 15;
    background: #fff; border: 1px solid #cbd5e1; border-radius: 16px;
    padding: 10px 14px; display: flex; align-items: center; justify-content: space-between; gap: 12px;
    box-shadow: 0 6px 20px rgba(10, 17, 40, 0.12);
  }
  .play-stats { display: flex; gap: 22px; }
  .play-stats div small { display: block; font-size: 11px; font-weight: 700; color: var(--muted); }
  .play-stats div b { display: block; font-size: 16px; font-weight: 900; color: var(--ink); }
  .btn-submit-pill {
    border: none; border-radius: 12px; padding: 11px 28px; font-size: 14px; font-weight: 900;
    background: linear-gradient(135deg, #0f766e 0%, #10b981 55%, #06b6d4 100%); color: #fff; cursor: pointer;
  }
  .btn-submit-pill:disabled { background: #e2e8f0; color: #94a3b8; cursor: not-allowed; }

  /* SESSION POPUP MODAL */
  .sess-row {
    width: 100%; background: #ecfdf5; border: 1.5px solid #6ee7b7; border-radius: 14px;
    padding: 13px 14px; display: flex; align-items: center; justify-content: space-between;
    cursor: pointer; text-align: left;
  }
  .sess-row b { display: block; font-size: 15px; font-weight: 900; color: var(--ink); }
  .sess-row small { display: block; font-size: 12px; font-weight: 600; color: var(--gold-dark); }
  .sess-check {
    width: 28px; height: 28px; border-radius: 50%; background: var(--ok);
    color: #fff; display: grid; place-items: center; font-weight: 900; font-size: 14px;
  }

  .btn-del { border: none; background: var(--bad-bg); color: var(--bad); font-weight: 800; border-radius: 8px; padding: 5px 8px; cursor: pointer; font-size: 11px; }

  /* DRAWER */
  .drawer-backdrop { position: fixed; inset: 0; background: rgba(7, 13, 31, 0.62); z-index: 70; display: flex; justify-content: flex-start; }
  .drawer { width: 82%; max-width: 310px; height: 100%; background: #fff; padding: 18px 14px 28px; overflow-y: auto; display: flex; flex-direction: column; gap: 8px; box-shadow: 8px 0 32px rgba(0,0,0,0.35); }
  .drawer-head { background: linear-gradient(135deg, #0f766e 0%, #10b981 55%, #06b6d4 100%); color: #fff; border-radius: 14px; padding: 14px; margin-bottom: 6px; }
  .drawer-head b { font-size: 16px; display: block; }
  .drawer-head small { color: #ccfbf1; font-size: 12px; font-weight: 700; }
  .d-item { border: none; background: #f8fafc; border-radius: 12px; padding: 12px; text-align: left; font-size: 13.5px; font-weight: 800; color: var(--ink); cursor: pointer; display: flex; justify-content: space-between; align-items: center; }
  .d-item:hover { background: var(--gold-light); }
  .d-badge { background: var(--bad); color: #fff; font-size: 10px; font-weight: 900; padding: 2px 7px; border-radius: 999px; }
  .setting-row { display: flex; justify-content: space-between; align-items: center; padding: 8px 0; border-bottom: 1px solid #f1f5f9; font-size: 13.5px; font-weight: 800; }
  .guide-list { display: flex; flex-direction: column; gap: 7px; font-size: 12.5px; color: var(--ink); line-height: 1.45; }
  .guide-list div { background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 10px; padding: 9px 11px; }

  .modal { position: fixed; inset: 0; background: rgba(7, 13, 31, 0.72); display: grid; place-items: center; padding: 18px; z-index: 60; }
  .modal-box { width: 100%; max-width: 380px; background: #fff; border-radius: 20px; padding: 18px; display: flex; flex-direction: column; gap: 10px; }
  .cm-head { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #e2e8f0; padding-bottom: 10px; }
  .cm-head h3 { font-size: 18px; font-weight: 900; color: var(--gold-dark); }
  .cm-close { width: 32px; height: 32px; border-radius: 50%; border: none; background: var(--gold-light); color: var(--gold-dark); font-weight: 900; cursor: pointer; }
  .cm-table { width: 100%; border-collapse: collapse; font-size: 13px; }
  .cm-table th, .cm-table td { padding: 8px 6px; border-bottom: 1px solid #f1f5f9; text-align: left; }
  .btn-ok { width: 100%; border: none; border-radius: 12px; padding: 12px; font-size: 14px; font-weight: 900; background: linear-gradient(135deg, #0f766e 0%, #10b981 55%, #06b6d4 100%); color: #fff; cursor: pointer; }

  .bnav { position: fixed; bottom: 0; left: 50%; transform: translateX(-50%); width: 100%; max-width: 420px; background: #fff; border-top: 1px solid #cbd5e1; display: grid; grid-template-columns: repeat(5, 1fr); padding: 6px 4px 8px; z-index: 25; }
  .bnav button { border: none; background: none; display: flex; flex-direction: column; align-items: center; gap: 2px; font-size: 9.5px; font-weight: 800; color: #64748b; cursor: pointer; }
  .bnav button span { font-size: 18px; }
  .bnav button.on { color: var(--gold-dark); }

  #toast { position: fixed; bottom: 78px; left: 50%; transform: translateX(-50%) translateY(16px); background: var(--ink); color: #99f6e4; font-size: 12.5px; font-weight: 700; padding: 9px 16px; border-radius: 999px; opacity: 0; pointer-events: none; transition: all 0.22s ease; z-index: 80; white-space: nowrap; }
  #toast.on { opacity: 1; transform: translateX(-50%) translateY(0); }
</style>
</head>
<body>
<div class="wrap">

  <!-- AUTH -->
  <section id="authPage" class="auth">
    <div class="hero">
      <h1>HANUMAN 800</h1>
      <p>Main Markets</p>
    </div>
    <div class="box">
      <div class="tabs">
        <button id="tLogin" class="on" type="button">Login</button>
        <button id="tReg" type="button">Register</button>
      </div>
      <form id="fLogin">
        <label for="lMob">Mobile number</label>
        <input id="lMob" inputmode="numeric" maxlength="10" required placeholder="10-digit mobile number">
        <label for="lPw">Password</label>
        <input id="lPw" type="password" required placeholder="Enter password">
        <button class="btn-gold" type="submit">Login</button>
      </form>
      <form id="fReg" class="hide">
        <label for="rName">Full name</label>
        <input id="rName" required maxlength="100" placeholder="Enter your name">
        <label for="rMob">Mobile number</label>
        <input id="rMob" inputmode="numeric" maxlength="10" required placeholder="10-digit mobile number">
        <label for="rMail">Email (optional)</label>
        <input id="rMail" type="email" maxlength="200" placeholder="you@example.com">
        <label for="rPw">Password</label>
        <input id="rPw" type="password" minlength="4" required placeholder="At least 4 characters">
        <button class="btn-gold" type="submit">Create Account</button>
      </form>
    </div>
  </section>

  <!-- HOME -->
  <section id="homePage" class="hide">
    <header class="top">
      <button class="icon-btn" id="menuBtn" type="button" aria-label="Menu">☰<span id="notifDot" class="notif-dot hide"></span></button>
      <div class="brand"><span>HANUMAN</span> 800</div>
      <div class="bal-pill" id="topBal">₹0.00</div>
    </header>

    <div class="qa-wrap">
      <div class="qa-grid">
        <button class="qa-btn" id="goDep" type="button"><div class="circle">＋</div><span>Deposit</span></button>
        <button class="qa-btn" id="goWd" type="button"><div class="circle">－</div><span>Withdraw</span></button>
        <button class="qa-btn wa" id="goWa" type="button"><div class="circle">💬</div><span>WhatsApp</span></button>
        <a class="qa-btn" id="goCall" href="tel:+919481360138"><div class="circle">📞</div><span>Call Us</span></a>
      </div>
    </div>

    <div class="ticker-wrap">
      <div class="ticker-track">
        <span class="ticker-item"><span class="ticker-dot">⚡</span> Refer and Earn 200</span>
        <span class="ticker-item"><span class="ticker-dot">•</span> ⚡ HANUMAN 800 Live Main Markets</span>
        <span class="ticker-item"><span class="ticker-dot">•</span> ⚡ Refer and Earn 200</span>
        <span class="ticker-item"><span class="ticker-dot">•</span> ⚡ HANUMAN 800 Live Main Markets</span>
      </div>
    </div>

    <div class="sec-tabs">
      <button type="button" class="sec-tab on" id="tabMarkets">Main Markets</button>
      <button type="button" class="sec-tab" id="tabResult">Result</button>
    </div>

    <div class="markets" id="marketList"></div>
    <div class="markets hide" id="resultList"></div>
  </section>

  <!-- DEPOSIT -->
  <section id="depPage" class="hide">
    <header class="subhead">
      <button class="back" id="depBack" type="button">←</button>
      <h2>Add Fund</h2>
    </header>
    <div class="pad">
      <div class="u-strip">
        <div><b id="dName">User</b><span id="dMob"></span></div>
        <div style="text-align:right"><small>Balance</small><b id="dBal">₹0.00</b></div>
      </div>
      <div class="card-box qr-box">
        <div id="qrWrap">Loading scanner...</div>
        <div id="upiWrap" style="font-weight:800;font-size:13px"></div>
      </div>
      <form class="card-box" id="fDep">
        <input id="dAmt" class="amt-big" type="number" min="1" step="0.01" value="300" required>
        <div class="presets" id="presets">
          <button type="button" class="preset on" data-amt="300">₹300</button>
          <button type="button" class="preset" data-amt="500">₹500</button>
          <button type="button" class="preset" data-amt="700">₹700</button>
          <button type="button" class="preset" data-amt="400">₹400</button>
          <button type="button" class="preset" data-amt="1000">₹1,000</button>
          <button type="button" class="preset" data-amt="2000">₹2,000</button>
        </div>
        <label style="font-size:12px;font-weight:800">Upload Payment Screenshot (Auto UTR)</label>
        <input id="dProof" type="file" accept="image/*" required>
        <input id="dUtr" class="utr-locked" readonly required placeholder="Auto-detected UTR (locked)">
        <div id="ocrStatus" class="ocr-status">Upload screenshot after paying to auto-detect 1 UTR.</div>
        <button class="btn-ok" id="depSubmitBtn" type="submit">Submit Deposit Request</button>
      </form>
    </div>
  </section>

  <!-- STEP 1: MARKET 22 GAME TYPES LIST -->
  <section id="gamePage" class="hide">
    <header class="subhead">
      <button class="back" id="gameBack" type="button">←</button>
      <h2 id="gameTitle">MARKET</h2>
      <div class="bal-pill" id="gameBal">₹0.00</div>
    </header>
    <div class="pad">
      <div class="glist" id="gameTypeList"></div>
    </div>
  </section>

  <!-- STEP 2: DEDICATED GAMEPLAY PAGE FOR ALL 22 GAME TYPES -->
  <section id="playPage" class="hide">
    <header class="subhead">
      <button class="back" id="playBack" type="button">←</button>
      <h2 id="playTitle">MARKET Game</h2>
      <div class="bal-pill" id="playBal">₹0.00</div>
    </header>
    <div class="pad">
      <div class="play-top-card" id="playSessionCard">
        <label for="playSessionSelect">Game Type</label>
        <select id="playSessionSelect">
          <option value="Open">Open</option>
          <option value="Close">Close</option>
        </select>
      </div>

      <div class="open-banner-row hide" id="playBannerCard">
        <span class="open-pill">OPEN ACTIVE</span>
        <span id="playBannerText">Bidding for OPEN Session (Single, Jodi, Pana)</span>
      </div>

      <div class="card-box hide" id="sdGridBox">
        <div class="sd-grid" id="sdGrid"></div>
      </div>

      <div id="stdEntryWrap" style="display:flex;flex-direction:column;gap:10px">
        <div class="entry-card">
          <div>
            <label id="stdNumLabel" for="stdNumInput">Enter Digit/Pana/Jodi</label>
            <input id="stdNumInput" placeholder="Enter Digit/Pana/Jodi">
          </div>
          <div>
            <label for="stdPtsInput">Points</label>
            <input id="stdPtsInput" type="number" min="1" step="0.01" placeholder="Enter points">
          </div>
        </div>
        <div class="add-more-wrap">
          <button type="button" class="btn-add-more" id="stdAddMoreBtn">Add more</button>
        </div>
        <div id="stdBidList"></div>
      </div>

      <div class="play-bottom-bar">
        <div class="play-stats">
          <div><small>Bids</small><b id="playBidsCount">0</b></div>
          <div><small>Points</small><b id="playPtsCount">0</b></div>
        </div>
        <button type="button" class="btn-submit-pill" id="playSubmitBtn" disabled>Submit</button>
      </div>
    </div>
  </section>

  <!-- SELECT GAME TYPE POPUP MODAL -->
  <div class="modal hide" id="sessionModal">
    <div class="modal-box">
      <div class="cm-head">
        <h3>Select Game Type</h3>
        <button type="button" class="cm-close" id="sessCloseBtn">✕</button>
      </div>
      <button type="button" class="sess-row" data-sess="Open">
        <div><b id="sessOpenTitle">Market Open</b><small>Bid running for Open</small></div>
        <span class="sess-check">✓</span>
      </button>
      <button type="button" class="sess-row" data-sess="Close">
        <div><b id="sessCloseTitle">Market Close</b><small>Bid running for Close</small></div>
        <span class="sess-check">✓</span>
      </button>
    </div>
  </div>

  <!-- WITHDRAW -->
  <section id="wdPage" class="hide">
    <header class="subhead">
      <button class="back" id="wdBack" type="button">←</button>
      <h2>Withdraw</h2>
    </header>
    <div class="pad">
      <form class="card-box" id="fWd">
        <input id="wAmt" type="number" min="1" step="0.01" required placeholder="Amount (₹)">
        <input id="wName" required placeholder="Account holder name">
        <input id="wAcc" required placeholder="Bank account number">
        <input id="wBank" required placeholder="Bank name">
        <input id="wIfsc" required maxlength="11" placeholder="IFSC code (e.g. SBIN0001234)">
        <button class="btn-ok" type="submit">Request Withdrawal</button>
      </form>
      <div id="wdHist"></div>
    </div>
  </section>

  <!-- ORDERS / PASSBOOK -->
  <section id="histPage" class="hide">
    <header class="subhead">
      <button class="back" id="histBack" type="button">←</button>
      <h2 id="histTitle">Orders &amp; Passbook</h2>
    </header>
    <div class="pad" id="histBody"></div>
  </section>

  <!-- DRAWER PAGES -->
  <section id="infoPage" class="hide">
    <header class="subhead">
      <button class="back" id="infoBack" type="button">←</button>
      <h2 id="infoTitle">Menu</h2>
    </header>
    <div class="pad" id="infoBody"></div>
  </section>

  <!-- SLIDE-OUT DRAWER -->
  <div class="drawer-backdrop hide" id="drawerBackdrop">
    <aside class="drawer" id="drawerPanel">
      <div class="drawer-head">
        <b id="drName">HANUMAN 800 User</b>
        <small id="drMob">+91 —</small>
      </div>
      <button type="button" class="d-item" data-info="profile"><span>👤 Profile</span><span>›</span></button>
      <button type="button" class="d-item" data-info="password"><span>🔑 Change Password</span><span>›</span></button>
      <button type="button" class="d-item" data-info="notifications"><span>🔔 Notification</span><span id="drNotifBadge" class="d-badge hide">0</span></button>
      <button type="button" class="d-item" data-info="rates"><span>📊 Games Rates</span><span>›</span></button>
      <button type="button" class="d-item" data-info="guide"><span>📘 App Guide</span><span>›</span></button>
      <button type="button" class="d-item" data-info="privacy"><span>🛡️ Privacy Policy</span><span>›</span></button>
      <button type="button" class="d-item" data-info="settings"><span>⚙️ Settings</span><span>›</span></button>
      <button type="button" class="d-item" id="drShare"><span>📤 Share App</span><span>›</span></button>
      <button type="button" class="d-item" id="drLogout" style="color:var(--bad)"><span>🚪 Logout</span><span>›</span></button>
    </aside>
  </div>

  <!-- CLOSED MARKET MODAL -->
  <div class="modal hide" id="closedModal">
    <div class="modal-box">
      <div class="cm-head">
        <h3 id="cmTitle">MARKET</h3>
        <button type="button" class="cm-close" id="cmCloseBtn">✕</button>
      </div>
      <div id="cmDate" style="font-size:12px;font-weight:700;color:var(--muted)"></div>
      <table class="cm-table">
        <thead><tr><th></th><th>Bid Last</th><th>Result</th></tr></thead>
        <tbody>
          <tr><td>Open</td><td id="cmOpenBid"></td><td id="cmOpenRes"></td></tr>
          <tr><td>Close</td><td id="cmCloseBid"></td><td id="cmCloseRes"></td></tr>
        </tbody>
      </table>
      <button type="button" class="btn-ok" id="cmOkBtn">OK</button>
    </div>
  </div>

  <nav class="bnav hide" id="bnav">
    <button type="button" id="navHist"><span>📜</span>HISTORY</button>
    <button type="button" id="navPass"><span>📒</span>PASSBOOK</button>
    <button type="button" class="on" id="navHome"><span>🏠</span>HOME</button>
    <button type="button" id="navFunds"><span>₹</span>FUNDS</button>
    <button type="button" id="navSettings"><span>⚙️</span>SETTINGS</button>
  </nav>

  <div id="toast" role="status"></div>
</div>

<script>
const API_BASE = "";
const TKEY = "m700-user-token";
const USED_UTR_KEY = "m700-used-utrs";
const WIN_NOTIF_KEY = "h800-win-notifs";
const SEEN_RES_KEY = "h800-seen-results";
const SETTINGS_KEY = "h800-settings";
const SETTLED_UI_KEY = "h800-ui-settled-orders";

const MARKETS = [
  { name: "SRIDEVI",        start: "06:00", bidEnd1: "11:30", res1: "11:35", open2: "11:35", close2: "12:30", res2: "12:35", days: "MON-SAT" },
  { name: "TIME BAZAR",     start: "06:00", bidEnd1: "12:55", res1: "13:05", open2: "13:05", close2: "13:55", res2: "14:05", days: "MON-SAT" },
  { name: "MADHUR DAY",     start: "06:00", bidEnd1: "13:25", res1: "13:30", open2: "13:30", close2: "14:20", res2: "14:25", days: "ALL DAY" },
  { name: "RAJDHANI DAY",   start: "06:00", bidEnd1: "15:15", res1: "15:20", open2: "15:20", close2: "17:15", res2: "17:20", days: "MON-SAT" },
  { name: "MILAN DAY",      start: "06:00", bidEnd1: "15:00", res1: "15:05", open2: "15:05", close2: "17:00", res2: "17:05", days: "MON-SAT" },
  { name: "KALYAN",         start: "06:00", bidEnd1: "15:25", res1: "15:30", open2: "15:30", close2: "17:30", res2: "17:35", days: "MON-SAT" },
  { name: "SRIDEVI NIGHT",  start: "14:00", bidEnd1: "19:10", res1: "19:15", open2: "19:15", close2: "20:10", res2: "20:15", days: "ALL DAY" },
  { name: "MADHUR NIGHT",   start: "14:00", bidEnd1: "20:25", res1: "20:30", open2: "20:30", close2: "22:25", res2: "22:30", days: "MON-SAT" },
  { name: "MILAN NIGHT",    start: "14:00", bidEnd1: "20:55", res1: "21:05", open2: "21:05", close2: "22:55", res2: "23:05", days: "MON-SAT" },
  { name: "RAJDHANI NIGHT", start: "14:00", bidEnd1: "21:35", res1: "21:40", open2: "21:40", close2: "23:35", res2: "23:40", days: "MON-FRI" },
  { name: "KALYAN NIGHT",   start: "14:00", bidEnd1: "21:40", res1: "21:45", open2: "21:45", close2: "23:40", res2: "23:45", days: "MON-FRI" },
  { name: "MAIN BAZAR",     start: "14:00", bidEnd1: "21:55", res1: "22:00", open2: "22:00", close2: "23:54", res2: "23:59", days: "MON-FRI" },
  { name: "SARA DAY",       start: "06:00", bidEnd1: "14:30", res1: "14:35", open2: "14:35", close2: "16:30", res2: "16:35", days: "ALL DAY" },
  { name: "SARA NIGHT",     start: "14:00", bidEnd1: "20:30", res1: "20:35", open2: "20:35", close2: "22:30", res2: "22:35", days: "ALL DAY" },
  { name: "ANDRA DAY",      start: "06:00", bidEnd1: "15:05", res1: "15:10", open2: "15:10", close2: "17:05", res2: "17:10", days: "ALL DAY" },
  { name: "ANDRA NIGHT",    start: "14:00", bidEnd1: "21:30", res1: "21:35", open2: "21:35", close2: "23:30", res2: "23:35", days: "ALL DAY" }
];

const GAME_TYPES_22 = [
  { id: "all_in_one",       name: "All In One",        ico: "◈", mode: "std", needsSession: false, label: "Enter Digit/Pana/Jodi", placeholder: "Enter Digit/Pana/Jodi", emptyHint: "Enter a Digit/Pana/Jodi with points and tap Add more" },
  { id: "single_digit",     name: "Single Digit",      ico: "1", mode: "sd",  needsSession: true },
  { id: "single_bulk",      name: "Single Digit Bulk", ico: "⊞", mode: "std", needsSession: true,  label: "Single Digit",          placeholder: "Enter Digit (0-9)",    emptyHint: "Enter Single Digit with points and tap Add more" },
  { id: "jodi_digit",       name: "Jodi Digit",        ico: "2", mode: "std", needsSession: false, label: "Jodi Digit",            placeholder: "Enter Jodi Digit",     emptyHint: "Enter Jodi Digit with points and tap Add more" },
  { id: "jodi_bulk",        name: "Jodi Digit Bulk",   ico: "▦", mode: "std", needsSession: false, label: "Jodi Digit",            placeholder: "Enter Jodi (00-99)",   emptyHint: "Enter Jodi Digit with points and tap Add more" },
  { id: "single_panna",     name: "Single Panna",      ico: "1", mode: "std", needsSession: true,  label: "Single Pana",           placeholder: "Enter Single Pana",    emptyHint: "Enter Single Pana with points and tap Add more" },
  { id: "single_panna_blk", name: "Single Panna Bulk", ico: "1", mode: "std", needsSession: true,  label: "Single Pana",           placeholder: "Enter Single Pana",    emptyHint: "Enter Single Pana with points and tap Add more" },
  { id: "double_panna",     name: "Double Panna",      ico: "2", mode: "std", needsSession: true,  label: "Double Pana",           placeholder: "Enter Double Pana",    emptyHint: "Enter Double Pana with points and tap Add more" },
  { id: "double_panna_blk", name: "Double Panna Bulk", ico: "2", mode: "std", needsSession: true,  label: "Double Pana",           placeholder: "Enter Double Pana",    emptyHint: "Enter Double Pana with points and tap Add more" },
  { id: "triple_panna",     name: "Triple Panna",      ico: "3", mode: "std", needsSession: true,  label: "Triple Pana",           placeholder: "Enter Triple Pana",    emptyHint: "Enter Triple Pana with points and tap Add more" },
  { id: "triple_panna_blk", name: "Triple Panna Bulk", ico: "3", mode: "std", needsSession: true,  label: "Triple Pana",           placeholder: "Enter Triple Pana",    emptyHint: "Enter Triple Pana with points and tap Add more" },
  { id: "sp_motor",         name: "SP Motor",          ico: "⚙", mode: "std", needsSession: true,  label: "SP Motor",              placeholder: "Enter Digits",         emptyHint: "Enter SP Motor digits with points and tap Add more" },
  { id: "dp_motor",         name: "DP Motor",          ico: "⚙", mode: "std", needsSession: true,  label: "DP Motor",              placeholder: "Enter Digits",         emptyHint: "Enter DP Motor digits with points and tap Add more" },
  { id: "red_brackets",     name: "Red Brackets",      ico: "◈", mode: "std", needsSession: false, label: "Red Bracket",           placeholder: "Enter Red Jodi",       emptyHint: "Enter Red Bracket with points and tap Add more" },
  { id: "odd_even",         name: "Odd Even",          ico: "⇅", mode: "std", needsSession: true,  label: "Odd / Even",            placeholder: "ODD or EVEN",          emptyHint: "Enter ODD or EVEN with points and tap Add more" },
  { id: "group_jodi",       name: "Group Jodi",        ico: "⧉", mode: "std", needsSession: false, label: "Group Jodi",            placeholder: "Enter Jodi",           emptyHint: "Enter Group Jodi with points and tap Add more" },
  { id: "digit_based_jodi", name: "Digit Based Jodi",  ico: "⌗", mode: "std", needsSession: false, label: "Digit Based Jodi",      placeholder: "Enter Digit / Jodi",   emptyHint: "Enter Digit Based Jodi with points and tap Add more" },
  { id: "sp_dp_tp",         name: "SP DP TP",          ico: "✦", mode: "std", needsSession: true,  label: "SP DP TP",              placeholder: "Enter Digit",          emptyHint: "Enter Digit with points and tap Add more" },
  { id: "choice_pana_spdp", name: "Choice Pana SP DP", ico: "❖", mode: "std", needsSession: true,  label: "Choice Pana",           placeholder: "Enter Pana",           emptyHint: "Enter Choice Pana with points and tap Add more" },
  { id: "half_sangam_a",    name: "Half Sangam A",     ico: "◐", mode: "std", needsSession: true,  label: "Open Digit - Close Pana", placeholder: "e.g. 5-128",         emptyHint: "Enter Open Digit - Close Pana with points and tap Add more" },
  { id: "half_sangam_b",    name: "Half Sangam B",     ico: "◑", mode: "std", needsSession: true,  label: "Open Pana - Close Digit", placeholder: "e.g. 128-5",         emptyHint: "Enter Open Pana - Close Digit with points and tap Add more" },
  { id: "full_sangam",      name: "Full Sangam",       ico: "●", mode: "std", needsSession: false, label: "Open Pana - Close Pana",  placeholder: "e.g. 128-345",       emptyHint: "Enter Open Pana - Close Pana with points and tap Add more" }
];

const SD_ORDER = [1, 6, 2, 7, 3, 8, 4, 9, 5, 0];

const $ = id => document.getElementById(id);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;" }[c]));
const rs = n => "₹" + Number(n || 0).toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const when = t => new Date(t).toLocaleString("en-IN", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });

let token = ""; try { token = localStorage.getItem(TKEY) || ""; } catch (e) {}
function setToken(t) { token = t || ""; try { t ? localStorage.setItem(TKEY, t) : localStorage.removeItem(TKEY); } catch (e) {} }

function loadJson(key, fallback) {
  try { return JSON.parse(localStorage.getItem(key) || "null") ?? fallback; } catch (e) { return fallback; }
}
function saveJson(key, val) {
  try { localStorage.setItem(key, JSON.stringify(val)); } catch (e) {}
}

let settings = { notifyResult: true, lang: "English", biometric: false, ...loadJson(SETTINGS_KEY, {}) };
let winNotifications = loadJson(WIN_NOTIF_KEY, []);
let seenResults = loadJson(SEEN_RES_KEY, {});
let unreadNotifs = 0;

function getUsedUtrs() { return new Set(loadJson(USED_UTR_KEY, [])); }
function markUtrUsed(utr) { const s = getUsedUtrs(); s.add(utr); saveJson(USED_UTR_KEY, [...s]); }
function isUtrDuplicate(utr) {
  if (!utr) return false;
  if (getUsedUtrs().has(utr)) return true;
  return (state.deps || []).some(d => String(d.utr || "").trim() === utr);
}

function getSettledUiSet() { return new Set(loadJson(SETTLED_UI_KEY, [])); }
function saveSettledUiSet(set) { saveJson(SETTLED_UI_KEY, [...set]); }

let state = { me: null, qr: "", upi: "", results: {}, deps: [], wds: [], orders: [], adj: [] };
let activeMarket = "";
let activeMarketPhase = "OPEN";
let activeGameType = GAME_TYPES_22[0];
let activeSession = "Open";
let pendingGameType = null;
let playBids = [];
let showResultsLine = false;
let ocrBusy = false;
let toastTimer;

function toast(msg) {
  const t = $("toast");
  t.textContent = msg;
  t.classList.add("on");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => t.classList.remove("on"), 2600);
}

async function api(path, data) {
  const headers = { "Content-Type": "application/json" };
  if (token) headers.Authorization = "Bearer " + token;
  const res = await fetch(API_BASE + path, {
    method: data === undefined ? "GET" : "POST",
    headers,
    body: data === undefined ? undefined : JSON.stringify(data)
  });
  let j = {};
  try { j = await res.json(); } catch (e) {}
  if (res.status === 401 && token) { setToken(""); showPage("authPage"); }
  if (!res.ok) throw new Error(typeof j.detail === "string" ? j.detail : "Request failed");
  return j;
}

function toMin(hhmm) { const [h, m] = hhmm.split(":").map(Number); return h * 60 + m; }
function fmt12(hhmm) {
  let [h, m] = hhmm.split(":").map(Number);
  const ampm = h >= 12 ? "PM" : "AM";
  h = h % 12 || 12;
  return `${String(h).padStart(2, "0")}:${String(m).padStart(2, "0")} ${ampm}`;
}
function isMarketDayActive(days) {
  const d = new Date().getDay();
  if (days === "ALL DAY") return true;
  if (days === "MON-SAT") return d >= 1 && d <= 6;
  if (days === "MON-FRI") return d >= 1 && d <= 5;
  return false;
}
function getMarketState(m) {
  if (!isMarketDayActive(m.days)) return { open: false, phase: "CLOSED", label: "CLOSED" };
  const now = new Date();
  const mins = now.getHours() * 60 + now.getMinutes();
  if (mins >= toMin(m.start) && mins < toMin(m.bidEnd1)) {
    return { open: true, phase: "OPEN", label: "OPEN" };
  }
  if (mins >= toMin(m.open2) && mins < toMin(m.close2)) {
    return { open: true, phase: "CLOSE_ONLY", label: "CLOSE ONLY" };
  }
  return { open: false, phase: "CLOSED", label: "CLOSED" };
}

function showPage(id) {
  ["authPage", "homePage", "depPage", "gamePage", "playPage", "wdPage", "histPage", "infoPage"]
    .forEach(p => $(p).classList.toggle("hide", p !== id));
  $("bnav").classList.toggle("hide", id === "authPage");
  window.scrollTo(0, 0);
}

function digitSumMod10(pana) {
  const digits = String(pana || "").replace(/\D/g, "");
  if (digits.length !== 3) return "";
  return String([...digits].reduce((a, b) => a + Number(b), 0) % 10);
}

function formatMarketResult(rObj) {
  if (!rObj) return "***_**_***";
  const raw = String(rObj.result || "").trim();
  if (/^\d{3}-\d{2}-\d{3}$/.test(raw)) return raw;
  const openP = rObj.open_pana && rObj.open_pana !== "***" ? String(rObj.open_pana).trim() : "";
  const closeP = rObj.close_pana && rObj.close_pana !== "***" ? String(rObj.close_pana).trim() : "";
  const jodi = rObj.jodi && rObj.jodi !== "**" ? String(rObj.jodi).trim() : "";
  if (openP && !closeP) return `${openP}-${jodi || digitSumMod10(openP)}`;
  if (openP && closeP) return `${openP}-${jodi || (digitSumMod10(openP) + digitSumMod10(closeP))}-${closeP}`;
  return raw || "***_**_***";
}

function detectResultChanges(newResults) {
  const map = newResults || {};
  for (const [marketName, rObj] of Object.entries(map)) {
    const val = formatMarketResult(rObj);
    if (!val || val === "***_**_***") continue;
    seenResults[marketName] = val;
  }
  saveJson(SEEN_RES_KEY, seenResults);
  syncNotifBadges();
}

function parseResultParts(raw) {
  const m = String(raw || "").match(/(\d{3})\D+(\d{2})\D+(\d{3})/);
  if (!m) return null;
  return {
    openPana: m[1],
    jodi: m[2],
    closePana: m[3],
    openDigit: digitSumMod10(m[1]),
    closeDigit: digitSumMod10(m[3]),
  };
}

function previewUiWins() {
  if (!state.me || !Array.isArray(state.orders) || !state.results) return;
  const settled = getSettledUiSet();
  let added = 0;

  const multMap = {
    "single digit": 9,
    "single digit bulk": 9,
    "jodi digit": 95,
    "jodi digit bulk": 95,
    "single panna": 150,
    "single panna bulk": 150,
    "double panna": 300,
    "double panna bulk": 300,
  };

  for (const o of state.orders) {
    const key = String(o.id ?? `${o.category}|${o.item}|${o.at}`);
    if (settled.has(key)) continue;

    const parts = parseResultParts(formatMarketResult(state.results[o.category]));
    if (!parts) continue;

    const m = String(o.item || "").match(/^([^(:]+?)(?:\s*\((OPEN|CLOSE)\))?\s*:\s*(.+)$/i);
    if (!m) continue;

    const gKey = m[1].trim().toLowerCase();
    const sess = (m[2] || "NONE").toUpperCase();
    const num = m[3].trim();
    const mult = multMap[gKey];
    if (!mult) continue;

    let won = false;
    if (gKey.startsWith("single digit")) {
      won = (sess === "OPEN" && num === parts.openDigit) || (sess === "CLOSE" && num === parts.closeDigit);
    } else if (gKey.startsWith("jodi digit")) {
      won = num === parts.jodi;
    } else if (gKey.startsWith("single panna") || gKey.startsWith("double panna")) {
      won = (sess === "OPEN" && num === parts.openPana) || (sess === "CLOSE" && num === parts.closePana);
    }

    if (won) {
      const payout = Number(o.total || 0) * mult;
      state.me.bal = Number(state.me.bal || 0) + payout;
      state.adj = state.adj || [];
      state.adj.unshift({ at: Date.now(), reason: `Win ${o.category} ${o.item}`, amt: payout });
      settled.add(key);
      added += 1;

      const entry = {
        id: `${key}-${Date.now()}`,
        market: o.category,
        item: o.item,
        payout,
        at: Date.now(),
      };
      winNotifications.unshift(entry);
      winNotifications = winNotifications.slice(0, 50);
      unreadNotifs += 1;

      if (settings.notifyResult && "Notification" in window && Notification.permission === "granted") {
        try { new Notification(`You Won in ${o.category}!`, { body: `${o.item} · Won ${rs(payout)}` }); } catch (_) {}
      }
    }
  }

  if (added) {
    saveSettledUiSet(settled);
    saveJson(WIN_NOTIF_KEY, winNotifications);
    syncNotifBadges();
    toast(`${added} winning bid(s) matched in view`);
  }
}

function syncNotifBadges() {
  const show = settings.notifyResult && unreadNotifs > 0;
  $("notifDot").classList.toggle("hide", !show);
  $("drNotifBadge").classList.toggle("hide", !show);
  $("drNotifBadge").textContent = String(unreadNotifs);
}

function renderGameTypeList() {
  const isCloseOnly = activeMarketPhase === "CLOSE_ONLY";
  const visibleGames = isCloseOnly
    ? GAME_TYPES_22.filter(g => g.needsSession)
    : GAME_TYPES_22;

  $("gameTypeList").innerHTML = visibleGames.map(g => `
    <button type="button" class="glist-row" data-gid="${esc(g.id)}">
      <div class="glist-ico">${esc(g.ico)}</div>
      <div class="glist-txt"><b>${esc(g.name)}</b></div>
      <div class="glist-arr">›</div>
    </button>
  `).join("");
}

function openPlayPage(gameType, sessionChoice) {
  activeGameType = gameType;
  activeSession = activeMarketPhase === "CLOSE_ONLY" ? "Close" : (sessionChoice || "Open");
  playBids = [];

  $("playTitle").textContent = `${activeMarket} ${gameType.name}`;
  $("playBal").textContent = rs(state.me?.bal || 0);

  const openOpt = $("playSessionSelect").querySelector('option[value="Open"]');
  if (openOpt) openOpt.disabled = (activeMarketPhase === "CLOSE_ONLY");

  if (gameType.id === "all_in_one") {
    $("playSessionCard").classList.add("hide");
    $("playBannerCard").classList.remove("hide");
  } else if (gameType.needsSession) {
    $("playSessionCard").classList.remove("hide");
    $("playBannerCard").classList.add("hide");
    $("playSessionSelect").value = activeSession;
  } else {
    $("playSessionCard").classList.add("hide");
    $("playBannerCard").classList.add("hide");
  }

  if (gameType.mode === "sd") {
    $("sdGridBox").classList.remove("hide");
    $("stdEntryWrap").classList.add("hide");
    $("sdGrid").innerHTML = SD_ORDER.map(d => `
      <div class="sd-cell">
        <div class="sd-num">${d}</div>
        <input type="number" min="1" step="0.01" inputmode="numeric" data-sd-digit="${d}" placeholder="Enter Points">
      </div>
    `).join("");
  } else {
    $("sdGridBox").classList.add("hide");
    $("stdEntryWrap").classList.remove("hide");
    $("stdNumLabel").textContent = gameType.label || "Number";
    $("stdNumInput").placeholder = gameType.placeholder || "Enter Number";
    $("stdNumInput").value = "";
    $("stdPtsInput").value = "";
  }

  renderPlaySummary();
  showPage("playPage");
}

function getSdEntries() {
  const out = [];
  document.querySelectorAll("[data-sd-digit]").forEach(inp => {
    const pts = Number(inp.value);
    if (pts > 0) out.push({ num: inp.dataset.sdDigit, pts, session: $("playSessionSelect").value });
  });
  return out;
}

function renderPlaySummary() {
  if (activeGameType.mode === "sd") {
    const entries = getSdEntries();
    const total = entries.reduce((s, x) => s + x.pts, 0);
    $("playBidsCount").textContent = String(entries.length);
    $("playPtsCount").textContent = String(total);
    $("playSubmitBtn").disabled = entries.length === 0;
    return;
  }

  const listEl = $("stdBidList");
  if (!playBids.length) {
    listEl.innerHTML = `
      <div class="empty-bids-box">
        <b>No bids added yet</b>
        <small>${esc(activeGameType.emptyHint || "Enter a value with points and tap Add more")}</small>
      </div>`;
  } else {
    listEl.innerHTML = `<div style="display:flex;flex-direction:column;gap:7px">` + playBids.map((b, i) => `
      <div class="hist-item">
        <div>
          <b>${esc(b.num)} ${activeGameType.needsSession ? `(${esc(b.session)})` : ""}</b>
          <small>${esc(activeGameType.name)} · ${rs(b.pts)}</small>
        </div>
        <button type="button" class="btn-del" data-rm-play="${i}">✕</button>
      </div>
    `).join("") + `</div>`;
  }

  const total = playBids.reduce((s, x) => s + x.pts, 0);
  $("playBidsCount").textContent = String(playBids.length);
  $("playPtsCount").textContent = String(total);
  $("playSubmitBtn").disabled = playBids.length === 0;
}

function renderAll() {
  const bal = rs(state.me?.bal || 0);
  $("topBal").textContent = bal;
  $("dBal").textContent = bal;
  $("gameBal").textContent = bal;
  $("playBal").textContent = bal;
  $("dName").textContent = state.me?.name || "User";
  $("dMob").textContent = state.me?.mob ? "+91 " + state.me.mob : "";
  $("drName").textContent = state.me?.name || "HANUMAN 800 User";
  $("drMob").textContent = state.me?.mob ? "+91 " + state.me.mob : "Not logged in";

  const resMap = state.results || {};
  $("marketList").innerHTML = MARKETS.map((m, idx) => {
    const st = getMarketState(m);
    const closedCls = !st.open ? "closed" : (st.phase === "CLOSE_ONLY" ? "close-only" : "");
    const btnCls = st.open ? "" : "closed";
    const r = formatMarketResult(resMap[m.name]);
    const timeText = showResultsLine
      ? `◷ Open Results: ${fmt12(m.res1)} • Close Results: ${fmt12(m.res2)}`
      : `◷ Open Bid: ${fmt12(m.bidEnd1)} • Close Bid: ${fmt12(m.close2)}`;
    return `
      <div class="mcard ${st.open ? "" : "closed"}" data-idx="${idx}">
        <div class="m-top">
          <div>
            <div class="m-name">${esc(m.name)} <span class="badge ${closedCls}"><span class="pulse-dot"></span>${st.label}</span></div>
            <div class="m-res">${esc(r)}</div>
          </div>
          <button type="button" class="play-btn ${btnCls}">${st.open ? "▶ PLAY" : "CLOSED"}</button>
        </div>
        <div class="m-times"><span>${timeText}</span><span>• ${m.days}</span></div>
      </div>`;
  }).join("");

  $("resultList").innerHTML = MARKETS.map(m => {
    const rObj = resMap[m.name] || {};
    return `
      <div class="res-card">
        <div class="res-head"><div class="m-name">${esc(m.name)}</div><span class="badge">${m.days}</span></div>
        <div class="res-digits">${esc(formatMarketResult(rObj))}</div>
        <div class="res-grid">
          <div class="res-pill">Open Result<b>${fmt12(m.res1)}</b></div>
          <div class="res-pill">Close Result<b>${fmt12(m.res2)}</b></div>
        </div>
      </div>`;
  }).join("");

  $("qrWrap").innerHTML = /^data:image\//.test(state.qr || "")
    ? `<img alt="UPI QR" src="${esc(state.qr)}">`
    : `<div style="padding:18px;color:var(--muted);font-size:13px">No QR uploaded yet</div>`;
  $("upiWrap").textContent = state.upi ? "UPI: " + state.upi : "";
  syncNotifBadges();
}

async function loadState() {
  if (!token) {
    const pub = await api("/api/results");
    state.results = pub.results || {};
    detectResultChanges(state.results);
    renderAll();
    return;
  }
  const s = await api("/api/me/state");
  state = { ...state, ...s };
  detectResultChanges(state.results);
  previewUiWins();
  renderAll();
}

function extractUtrFromText(text) {
  const cleaned = String(text || "");
  const tagged = cleaned.match(/(?:utr|upi\s*ref|ref\s*no|transaction\s*id)[^0-9]{0,12}(\d{12})/i);
  if (tagged) return tagged[1];
  const m12 = cleaned.match(/\b\d{12}\b/);
  return m12 ? m12[0] : "";
}

$("dProof").onchange = async e => {
  const file = e.target.files?.[0];
  if (!file) return;
  if ($("dUtr").value) { toast("UTR already given"); e.target.value = ""; return; }
  if (!window.Tesseract) {
    $("ocrStatus").textContent = "OCR engine unavailable. Reload page.";
    $("ocrStatus").className = "ocr-status err";
    return;
  }
  ocrBusy = true;
  $("depSubmitBtn").disabled = true;
  $("ocrStatus").textContent = "Reading UTR from screenshot...";
  $("ocrStatus").className = "ocr-status";
  try {
    const { data } = await Tesseract.recognize(file, "eng");
    const utr = extractUtrFromText(data?.text || "");
    if (!utr) {
      $("ocrStatus").textContent = "Could not detect 12-digit UTR. Upload a clearer screenshot.";
      $("ocrStatus").className = "ocr-status err";
      e.target.value = "";
      return;
    }
    if (isUtrDuplicate(utr)) {
      $("ocrStatus").textContent = "UTR already given";
      $("ocrStatus").className = "ocr-status err";
      toast("UTR already given");
      e.target.value = "";
      return;
    }
    $("dUtr").value = utr;
    $("dProof").disabled = true;
    $("ocrStatus").textContent = `Detected & locked UTR: ${utr}`;
    $("ocrStatus").className = "ocr-status ok";
    toast("UTR detected");
  } catch (err) {
    $("ocrStatus").textContent = "OCR failed. Try another screenshot.";
    $("ocrStatus").className = "ocr-status err";
    e.target.value = "";
  } finally {
    ocrBusy = false;
    $("depSubmitBtn").disabled = false;
  }
};

$("fDep").onsubmit = async e => {
  e.preventDefault();
  if (ocrBusy) return toast("Reading screenshot...");
  const amtNum = Number($("dAmt").value);
  const utrVal = ($("dUtr").value || "").trim();
  if (!(amtNum > 0)) return toast("Enter a valid amount");
  if (!utrVal) return toast("Upload screenshot to detect UTR");
  if (isUtrDuplicate(utrVal)) {
    $("ocrStatus").textContent = "UTR already given";
    $("ocrStatus").className = "ocr-status err";
    return toast("UTR already given");
  }
  try {
    await api("/api/deposits", { amount: amtNum, utr: utrVal });
    markUtrUsed(utrVal);
    $("dUtr").value = "";
    $("dProof").disabled = false;
    $("dProof").value = "";
    $("ocrStatus").textContent = "Deposit submitted. Upload next screenshot for a new deposit.";
    $("ocrStatus").className = "ocr-status ok";
    await loadState();
    toast("Deposit submitted");
  } catch (err) {
    if (/already|duplicate/i.test(err.message)) {
      markUtrUsed(utrVal);
      $("ocrStatus").textContent = "UTR already given";
      $("ocrStatus").className = "ocr-status err";
      toast("UTR already given");
    } else {
      toast(err.message);
    }
  }
};

$("marketList").onclick = e => {
  const card = e.target.closest(".mcard");
  if (!card) return;
  const m = MARKETS[+card.dataset.idx];
  const st = getMarketState(m);
  if (!st.open) {
    $("cmTitle").textContent = m.name;
    $("cmDate").textContent = new Date().toLocaleDateString("en-IN", { weekday: "long", day: "numeric", month: "short", year: "numeric" });
    $("cmOpenBid").textContent = fmt12(m.bidEnd1);
    $("cmOpenRes").textContent = fmt12(m.res1);
    $("cmCloseBid").textContent = fmt12(m.close2);
    $("cmCloseRes").textContent = fmt12(m.res2);
    $("closedModal").classList.remove("hide");
    return;
  }
  activeMarket = m.name;
  activeMarketPhase = st.phase;
  $("gameTitle").textContent = m.name;
  renderGameTypeList();
  showPage("gamePage");
};

$("gameTypeList").onclick = e => {
  const row = e.target.closest(".glist-row");
  if (!row) return;
  const gt = GAME_TYPES_22.find(g => g.id === row.dataset.gid);
  if (!gt) return;
  if (gt.needsSession) {
    if (activeMarketPhase === "CLOSE_ONLY") {
      openPlayPage(gt, "Close");
    } else {
      pendingGameType = gt;
      $("sessOpenTitle").textContent = `${activeMarket} Open`;
      $("sessCloseTitle").textContent = `${activeMarket} Close`;
      $("sessionModal").classList.remove("hide");
    }
  } else {
    if (activeMarketPhase === "CLOSE_ONLY") {
      return toast("Open/Jodi bidding is closed for this market");
    }
    openPlayPage(gt, "Open");
  }
};

$("sessCloseBtn").onclick = () => $("sessionModal").classList.add("hide");
$("sessionModal").onclick = e => {
  if (e.target === $("sessionModal")) { $("sessionModal").classList.add("hide"); return; }
  const row = e.target.closest("[data-sess]");
  if (!row || !pendingGameType) return;
  $("sessionModal").classList.add("hide");
  openPlayPage(pendingGameType, row.dataset.sess);
};

$("playBack").onclick = () => showPage("gamePage");

$("playSessionSelect").onchange = () => {
  if (activeMarketPhase === "CLOSE_ONLY") {
    $("playSessionSelect").value = "Close";
  }
  activeSession = $("playSessionSelect").value;
  playBids.forEach(b => { b.session = activeSession; });
  renderPlaySummary();
};

$("sdGrid").oninput = () => renderPlaySummary();

$("stdAddMoreBtn").onclick = () => {
  const num = ($("stdNumInput").value || "").trim();
  const pts = Number($("stdPtsInput").value);
  if (!num || !(pts > 0)) return toast(`Enter ${activeGameType.label || "Number"} and Points`);
  playBids.push({ num, pts, session: $("playSessionSelect").value });
  $("stdNumInput").value = "";
  $("stdPtsInput").value = "";
  renderPlaySummary();
};

$("stdBidList").onclick = e => {
  const btn = e.target.closest("[data-rm-play]");
  if (!btn) return;
  playBids.splice(+btn.dataset.rmPlay, 1);
  renderPlaySummary();
};

$("playSubmitBtn").onclick = async () => {
  const queue = activeGameType.mode === "sd" ? getSdEntries() : [...playBids];
  if (!queue.length) return toast("Add at least one bid first");
  $("playSubmitBtn").disabled = true;
  let placed = 0;
  try {
    for (const b of queue) {
      const sessTag = activeGameType.needsSession ? ` (${b.session.toUpperCase()})` : "";
      await api("/api/orders", {
        category: activeMarket,
        item: `${activeGameType.name}${sessTag}: ${b.num}`,
        price: b.pts,
        quantity: 1
      });
      placed += 1;
    }
    if (activeGameType.mode === "sd") {
      document.querySelectorAll("[data-sd-digit]").forEach(inp => { inp.value = ""; });
    } else {
      playBids = [];
    }
    renderPlaySummary();
    await loadState();
    toast(`${placed} bid(s) submitted`);
  } catch (err) {
    await loadState().catch(() => {});
    renderPlaySummary();
    toast(placed ? `${placed} submitted, then failed: ${err.message}` : err.message);
  }
};

function openDrawer() { $("drawerBackdrop").classList.remove("hide"); }
function closeDrawer() { $("drawerBackdrop").classList.add("hide"); }

function doLogout() {
  setToken("");
  state = { me: null, qr: "", upi: "", results: {}, deps: [], wds: [], orders: [], adj: [] };
  showPage("authPage");
  toast("Logged out");
}

function openInfoPage(section) {
  closeDrawer();
  showPage("infoPage");
  const body = $("infoBody");

  if (section === "profile") {
    $("infoTitle").textContent = "Profile";
    body.innerHTML = `<div class="card-box">
      <div><b>Name:</b> ${esc(state.me?.name || "User")}</div>
      <div><b>Mobile:</b> ${esc(state.me?.mob ? "+91 " + state.me.mob : "-")}</div>
      <div><b>Wallet Balance:</b> ${rs(state.me?.bal || 0)}</div>
    </div>`;
  } else if (section === "password") {
    $("infoTitle").textContent = "Change Password";
    body.innerHTML = `<form class="card-box" id="fChgPw">
      <input id="oldPw" type="password" required placeholder="Current password">
      <input id="newPw" type="password" minlength="4" required placeholder="New password (min 4 chars)">
      <button class="btn-ok" type="submit">Update Password</button>
    </form>`;
    $("fChgPw").onsubmit = async e => {
      e.preventDefault();
      try {
        await api("/api/change-password", { old_password: $("oldPw").value, new_password: $("newPw").value });
        $("fChgPw").reset();
        toast("Password updated");
      } catch (err) { toast(err.message); }
    };
  } else if (section === "notifications") {
    $("infoTitle").textContent = "Notifications";
    unreadNotifs = 0;
    syncNotifBadges();
    body.innerHTML = winNotifications.length
      ? winNotifications.map(n => `
          <div class="hist-item">
            <div>
              <b>🏆 Won in ${esc(n.market)}</b>
              <small>${esc(n.item)} · ${when(n.at)}</small>
            </div>
            <b style="color:var(--ok)">+${rs(n.payout)}</b>
          </div>`).join("")
      : `<div class="card-box" style="text-align:center;color:var(--muted)">No win notifications yet. Alerts appear only when you win a bid.</div>`;
  } else if (section === "rates") {
    $("infoTitle").textContent = "Games Rates";
    body.innerHTML = `<div class="card-box guide-list">
      <div><b>Single Digit:</b> 1 ka 9</div>
      <div><b>Jodi Digit:</b> 1 ka 95</div>
      <div><b>Single Panna:</b> 1 ka 150</div>
      <div><b>Double Panna:</b> 1 ka 300</div>
      <div><b>Triple Panna:</b> </div>
      <div><b>Half Sangam:</b> </div>
      <div><b>Full Sangam:</b> </div>
    </div>`;
  } else if (section === "guide") {
    $("infoTitle").textContent = "App Guide";
    body.innerHTML = `<div class="card-box guide-list">
      <div><b>1. Markets (16):</b> ${MARKETS.map(m => esc(m.name)).join(", ")} — each follows its own schedule (MON-FRI, MON-SAT, or ALL DAY) with Open and Close cutoffs displayed in 12-hour format. Closed markets show a summary modal instead of gameplay.</div>
      <div><b>2. Game Types (22):</b> ${GAME_TYPES_22.map(g => esc(g.name)).join(", ")} — session games prompt Open or Close first during the Open window. After Open bid ends, only Close-session games remain open.</div>
      <div><b>3. Single Digit &amp; Entry Modes:</b> Single Digit uses the 1–5 / 6–0 points grid; list, bulk, and sangam modes use the entry card, Add more, bid list, and the bottom Bids | Points | Submit bar.</div>
      <div><b>4. Deposits &amp; Auto UTR:</b> Pick a preset or custom amount in Add Fund, scan the QR/UPI code, pay in your UPI app, upload the screenshot to auto-detect and lock the 12-digit UTR (duplicates blocked), and submit for approval.</div>
      <div><b>5. Orders, Passbook &amp; Withdrawals:</b> Orders tracks placed bids; Passbook combines deposits, withdrawals, admin adjustments, and order debits; Withdraw submits bank details and IFSC, and WhatsApp opens support.</div>
    </div>`;
  } else if (section === "privacy") {
    $("infoTitle").textContent = "Privacy Policy";
    body.innerHTML = `<div class="card-box guide-list">
      <div><b>1. Information We Collect:</b> Account profile (name, mobile, optional email, login credentials), wallet ledger (deposits, locked UTRs, withdrawal bank holder/account/bank/IFSC details, admin adjustments, orders), uploaded payment screenshots, and local preferences (notifications, language, biometric lock).</div>
      <div><b>2. How We Use Information:</b> Authenticate sessions, credit/debit balances, verify deposit UTRs, block duplicate claims, process withdrawals, reconcile orders/passbook entries, and send optional win alerts.</div>
      <div><b>3. Payment Screenshots &amp; OCR:</b> Screenshots are processed strictly to extract UTR numbers and verify payment claims. They are never sold, rented, or used for third-party advertising profiles.</div>
      <div><b>4. Sharing &amp; Infrastructure:</b> Shared only with core hosting, database, and OCR providers required to run HANUMAN 800, or when required by law. External support chats (such as WhatsApp) only receive what you choose to share.</div>
      <div><b>5. Security &amp; Retention:</b> Bearer tokens protect API requests; UI preferences stay in local storage while financial and audit records are retained as needed for reconciliation and dispute checks.</div>
      <div><b>6. Your Controls &amp; Support:</b> Update your password in Change Password, adjust toggles in Settings, log out from the drawer menu to clear tokens, or contact support via WhatsApp.</div>
      <div><b>7. Policy Updates:</b> Revisions take effect when published inside HANUMAN 800 (Effective: December 2026).</div>
    </div>`;
  } else if (section === "settings") {
    $("infoTitle").textContent = "Settings";
    body.innerHTML = `<div class="card-box">
      <div class="setting-row"><span>Win Notification</span><input type="checkbox" id="setNotif" ${settings.notifyResult ? "checked" : ""}></div>
      <div class="setting-row"><span>Language</span>
        <select id="setLang" style="width:auto">
          ${["English", "Hindi", "Kannada", "Telugu"].map(l => `<option ${settings.lang === l ? "selected" : ""}>${l}</option>`).join("")}
        </select>
      </div>
      <div class="setting-row"><span>Biometric Lock</span><input type="checkbox" id="setBio" ${settings.biometric ? "checked" : ""}></div>
    </div>`;
    $("setNotif").onchange = async e => {
      settings.notifyResult = e.target.checked;
      saveJson(SETTINGS_KEY, settings);
      if (settings.notifyResult && "Notification" in window && Notification.permission === "default") {
        try { await Notification.requestPermission(); } catch (_) {}
      }
      syncNotifBadges();
      toast(settings.notifyResult ? "Notifications ON" : "Notifications OFF");
    };
    $("setLang").onchange = e => { settings.lang = e.target.value; saveJson(SETTINGS_KEY, settings); toast("Language saved"); };
    $("setBio").onchange = e => { settings.biometric = e.target.checked; saveJson(SETTINGS_KEY, settings); toast("Biometric setting saved"); };
  }
}

$("menuBtn").onclick = openDrawer;
$("drawerBackdrop").onclick = e => { if (e.target === $("drawerBackdrop")) closeDrawer(); };
$("drawerPanel").onclick = e => {
  const btn = e.target.closest("[data-info]");
  if (btn) openInfoPage(btn.dataset.info);
};
$("drShare").onclick = async () => {
  closeDrawer();
  const url = window.location.href;
  if (navigator.share) { try { await navigator.share({ title: "HANUMAN 800", url }); return; } catch (_) {} }
  try { await navigator.clipboard.writeText(url); toast("Link copied"); } catch (_) { toast(url); }
};
$("drLogout").onclick = () => { closeDrawer(); doLogout(); };
$("infoBack").onclick = () => showPage("homePage");

$("tLogin").onclick = () => { $("tLogin").classList.add("on"); $("tReg").classList.remove("on"); $("fLogin").classList.remove("hide"); $("fReg").classList.add("hide"); };
$("tReg").onclick = () => { $("tReg").classList.add("on"); $("tLogin").classList.remove("on"); $("fReg").classList.remove("hide"); $("fLogin").classList.add("hide"); };

$("fLogin").onsubmit = async e => {
  e.preventDefault();
  try {
    const j = await api("/api/login", { mobile: $("lMob").value.trim(), password: $("lPw").value });
    setToken(j.token); await loadState(); showPage("homePage"); toast("Logged in");
  } catch (err) { toast(err.message); }
};

$("fReg").onsubmit = async e => {
  e.preventDefault();
  try {
    const j = await api("/api/register", {
      full_name: $("rName").value.trim(), mobile: $("rMob").value.trim(),
      email: $("rMail").value.trim(), password: $("rPw").value
    });
    setToken(j.token); await loadState(); showPage("homePage"); toast("Account created");
  } catch (err) { toast(err.message); }
};

$("fWd").onsubmit = async e => {
  e.preventDefault();
  try {
    await api("/api/withdrawals", {
      amount: Number($("wAmt").value), account_name: $("wName").value.trim(),
      account_number: $("wAcc").value.trim(), bank_name: $("wBank").value.trim(),
      ifsc: $("wIfsc").value.trim().toUpperCase()
    });
    $("fWd").reset(); await loadState(); toast("Withdrawal requested");
  } catch (err) { toast(err.message); }
};

function openHistory(mode) {
  $("histTitle").textContent = mode === "pass" ? "Passbook" : "History";
  const rows = mode === "pass"
    ? [
        ...(state.deps || []).map(x => ({ at: x.at, t: `Deposit (${x.st}) · UTR ${x.utr}`, amt: "+" + rs(x.amt) })),
        ...(state.wds || []).map(x => ({ at: x.at, t: `Withdraw (${x.st})`, amt: "-" + rs(x.amt) })),
        ...(state.adj || []).map(x => ({ at: x.at, t: `Admin: ${x.reason}`, amt: (x.amt >= 0 ? "+" : "") + rs(x.amt) })),
        ...(state.orders || []).map(x => ({ at: x.at, t: `${x.category} · ${x.item}`, amt: "-" + rs(x.total) }))
      ].sort((a, b) => b.at - a.at)
    : (state.orders || []).map(x => ({ at: x.at, t: `${x.category} · ${x.item} (${x.qty}×)`, amt: rs(x.total) }));
  $("histBody").innerHTML = rows.length
    ? rows.map(r => `<div class="hist-item"><div><b>${esc(r.t)}</b><small>${when(r.at)}</small></div><b>${esc(r.amt)}</b></div>`).join("")
    : `<div class="card-box" style="text-align:center;color:var(--muted)">No entries yet</div>`;
  showPage("histPage");
}

$("presets").onclick = e => {
  const b = e.target.closest(".preset");
  if (!b) return;
  document.querySelectorAll(".preset").forEach(x => x.classList.toggle("on", x === b));
  $("dAmt").value = b.dataset.amt;
};

function setHomeTab(tab) {
  $("tabMarkets").classList.toggle("on", tab === "markets");
  $("tabResult").classList.toggle("on", tab === "result");
  $("marketList").classList.toggle("hide", tab === "result");
  $("resultList").classList.toggle("hide", tab !== "result");
}
$("tabMarkets").onclick = () => setHomeTab("markets");
$("tabResult").onclick = () => setHomeTab("result");

$("goDep").onclick = () => showPage("depPage");
$("navFunds").onclick = () => showPage("depPage");
$("goWd").onclick = () => showPage("wdPage");
$("goWa").onclick = () => window.open("https://wa.me/919481360138", "_blank", "noopener,noreferrer");
$("navHist").onclick = () => openHistory("orders");
$("navPass").onclick = () => openHistory("pass");
$("navSettings").onclick = () => openInfoPage("settings");
$("depBack").onclick = () => showPage("homePage");
$("gameBack").onclick = () => showPage("homePage");
$("wdBack").onclick = () => showPage("homePage");
$("histBack").onclick = () => showPage("homePage");
$("navHome").onclick = () => showPage("homePage");
$("cmCloseBtn").onclick = () => $("closedModal").classList.add("hide");
$("cmOkBtn").onclick = () => $("closedModal").classList.add("hide");

setInterval(() => { showResultsLine = !showResultsLine; renderAll(); }, 3000);
setInterval(() => { if (token && !document.hidden) loadState().catch(() => {}); }, 15000);

loadState().then(() => { if (token) showPage("homePage"); else showPage("authPage"); }).catch(() => showPage("authPage"));
</script>
</body>
</html>
