/* Interactive research figures. Each demo is self-contained and starts when its container exists. */
(function () {
  const regRedraw = f => (window.__redraw = window.__redraw || []).push(f);
  const css = (v) => getComputedStyle(document.documentElement).getPropertyValue(v).trim();
  const lerp = (a, b, t) => a + (b - a) * t;
  function colormap(t) { // 0..1, cool paper -> deep navy, via accent-2 for mid
    t = Math.max(0, Math.min(1, t));
    const stops = [[246,244,239],[194,206,224],[120,150,190],[31,58,95],[16,25,40]];
    const x = t * (stops.length - 1), i = Math.min(Math.floor(x), stops.length - 2), f = x - i;
    const c = stops[i].map((v, k) => Math.round(lerp(v, stops[i+1][k], f)));
    return `rgb(${c[0]},${c[1]},${c[2]})`;
  }
  function heatmap(t) { // 0..1 blue -> orange
    t = Math.max(0, Math.min(1, t));
    const stops = [[31,58,95],[90,140,190],[236,232,223],[224,138,95],[194,86,43]];
    const x = t * (stops.length - 1), i = Math.min(Math.floor(x), stops.length - 2), f = x - i;
    const c = stops[i].map((v, k) => Math.round(lerp(v, stops[i+1][k], f)));
    return `rgb(${c[0]},${c[1]},${c[2]})`;
  }
  function bind(root, id, cb) {
    const el = root.querySelector('#' + id), out = root.querySelector('output[for="' + id + '"]');
    const upd = () => { if (out) out.value = el.value; cb(parseFloat(el.value)); };
    el.addEventListener('input', upd); if (out) out.value = el.value; return el;
  }

  /* ---------------- 1. Live SIMP topology optimization (2D MBB / cantilever) ---------------- */
  function demoTO(root) {
    const cv = root.querySelector('canvas'), ctx = cv.getContext('2d');
    const nelx = 60, nely = 24; cv.width = nelx * 10; cv.height = nely * 10;
    let volfrac = 0.4, rmin = 1.8, penal = 3, problem = 'mbb', running = false, iter = 0, x, xPhys, loadX = 1.0;
    // element stiffness (Q4, E=1, nu=0.3)
    const nu = 0.3, A11=[12,3,-6,-3,3,12,3,0,-6,3,12,-3,-3,0,-3,12], A12=[-6,-3,0,3,-3,-6,-3,-6,0,-3,-6,3,3,-6,3,-6];
    const B11=[-4,3,-2,9,3,-4,-9,4,-2,-9,-4,-3,9,4,-3,-4], B12=[2,-3,4,-9,-3,2,9,-2,4,9,2,3,-9,-2,3,2];
    const KE = new Float64Array(64);
    const m4 = (a) => { const M = []; for (let i = 0; i < 4; i++) M.push(a.slice(i*4, i*4+4)); return M; };
    const a11=m4(A11),a12=m4(A12),b11=m4(B11),b12=m4(B12);
    const blk = (p,q,i,j) => { // 8x8 from blocks [[p,q],[q^T,p]]
      const bi = i < 4 ? 0 : 1, bj = j < 4 ? 0 : 1, ii = i % 4, jj = j % 4;
      if (bi === bj) return p[ii][jj]; return bi === 0 ? q[ii][jj] : q[jj][ii];
    };
    for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++)
      KE[i*8+j] = (blk(a11,a12,i,j) + nu * blk(b11,b12,i,j)) / (1 - nu*nu) / 24;
    const ndof = 2 * (nelx+1) * (nely+1);
    const edof = new Int32Array(nelx*nely*8);
    for (let ex = 0; ex < nelx; ex++) for (let ey = 0; ey < nely; ey++) {
      const el = ey + ex*nely, n1 = (nely+1)*ex + ey, n2 = (nely+1)*(ex+1) + ey;
      const d = [2*n1+2,2*n1+3,2*n2+2,2*n2+3,2*n2,2*n2+1,2*n1,2*n1+1];
      for (let k = 0; k < 8; k++) edof[el*8+k] = d[k];
    }
    // filter weights
    let H = [], Hs;
    function buildFilter() {
      H = []; Hs = new Float64Array(nelx*nely);
      const r = Math.ceil(rmin) - 1;
      for (let i = 0; i < nelx; i++) for (let j = 0; j < nely; j++) {
        const e1 = i*nely + j, list = [];
        for (let k = Math.max(i-r,0); k <= Math.min(i+r,nelx-1); k++) for (let l = Math.max(j-r,0); l <= Math.min(j+r,nely-1); l++) {
          const w = rmin - Math.hypot(i-k, j-l); if (w > 0) { list.push([k*nely+l, w]); Hs[e1] += w; }
        }
        H.push(list);
      }
    }
    const filt = (v) => { const o = new Float64Array(v.length); for (let e = 0; e < v.length; e++) { let s = 0; for (const [k,w] of H[e]) s += w*v[k]; o[e] = s/Hs[e]; } return o; };
    let fixed, F;
    function setup() {
      fixed = new Uint8Array(ndof); F = new Float64Array(ndof);
      if (problem === 'mbb') { // half MBB: left edge x-fixed, bottom-right y-fixed, load top-left
        for (let j = 0; j <= nely; j++) fixed[2*j] = 1;
        fixed[2*(nelx+1)*(nely+1) - 1] = 1;
        const lx = Math.round(loadX * 0); F[1] = -1;
      } else { // cantilever: left edge fully fixed, load at right end, height set by loadX
        for (let j = 0; j <= nely; j++) { fixed[2*j] = 1; fixed[2*j+1] = 1; }
        const ny = Math.round(lerp(0, nely, 1 - loadX)); F[2*((nely+1)*nelx + ny) + 1] = -1;
      }
      x = new Float64Array(nelx*nely).fill(volfrac); xPhys = filt(x); iter = 0;
    }
    function solve(xP) { // preconditioned CG on K(x) u = F, element-by-element matvec
      const Emin = 1e-9, E = new Float64Array(nelx*nely);
      for (let e = 0; e < E.length; e++) E[e] = Emin + Math.pow(xP[e], penal) * (1 - Emin);
      const diag = new Float64Array(ndof);
      for (let e = 0; e < E.length; e++) for (let k = 0; k < 8; k++) diag[edof[e*8+k]] += E[e]*KE[k*8+k];
      const matvec = (u, out) => { out.fill(0);
        for (let e = 0; e < E.length; e++) { const o = e*8, Ee = E[e];
          for (let i = 0; i < 8; i++) { let s = 0; for (let j = 0; j < 8; j++) s += KE[i*8+j]*u[edof[o+j]]; out[edof[o+i]] += Ee*s; } }
        for (let d = 0; d < ndof; d++) if (fixed[d]) out[d] = 0; };
      const u = new Float64Array(ndof), r = new Float64Array(ndof), z = new Float64Array(ndof), p = new Float64Array(ndof), Ap = new Float64Array(ndof);
      for (let d = 0; d < ndof; d++) r[d] = fixed[d] ? 0 : F[d];
      for (let d = 0; d < ndof; d++) { z[d] = r[d]/diag[d]; p[d] = z[d]; }
      let rz = 0; for (let d = 0; d < ndof; d++) rz += r[d]*z[d];
      const r0 = Math.sqrt(rz);
      for (let it = 0; it < 600; it++) {
        matvec(p, Ap); let pAp = 0; for (let d = 0; d < ndof; d++) pAp += p[d]*Ap[d];
        const a = rz/pAp; let rr = 0;
        for (let d = 0; d < ndof; d++) { u[d] += a*p[d]; r[d] -= a*Ap[d]; rr += r[d]*r[d]; }
        if (Math.sqrt(rr) < 1e-7 * Math.max(r0,1e-12)) break;
        let rz2 = 0; for (let d = 0; d < ndof; d++) { z[d] = r[d]/diag[d]; rz2 += r[d]*z[d]; }
        const b = rz2/rz; rz = rz2; for (let d = 0; d < ndof; d++) p[d] = z[d] + b*p[d];
      }
      return { u, E };
    }
    let compliance = 0;
    function step() {
      const { u } = solve(xPhys);
      const dc = new Float64Array(nelx*nely), ce = new Float64Array(nelx*nely); compliance = 0;
      for (let e = 0; e < dc.length; e++) { let s = 0; const o = e*8;
        for (let i = 0; i < 8; i++) { let t = 0; for (let j = 0; j < 8; j++) t += KE[i*8+j]*u[edof[o+j]]; s += u[edof[o+i]]*t; }
        ce[e] = s; const xp = Math.pow(xPhys[e], penal); compliance += (1e-9 + xp*(1-1e-9))*s;
        dc[e] = -penal*Math.pow(xPhys[e], penal-1)*(1-1e-9)*s; }
      const dcf = filt(dc), dvf = filt(new Float64Array(dc.length).fill(1));
      let l1 = 0, l2 = 1e9, xnew = new Float64Array(x.length), move = 0.2;
      while ((l2 - l1)/(l1 + l2) > 1e-3) { const lm = 0.5*(l1+l2); let s = 0;
        for (let e = 0; e < x.length; e++) { const v = x[e]*Math.sqrt(Math.max(-dcf[e]/dvf[e]/lm, 0));
          xnew[e] = Math.max(0, Math.max(x[e]-move, Math.min(1, Math.min(x[e]+move, v)))); }
        const xp = filt(xnew); for (let e = 0; e < xp.length; e++) s += xp[e];
        if (s > volfrac*x.length) l1 = lm; else l2 = lm; }
      let ch = 0; for (let e = 0; e < x.length; e++) { ch = Math.max(ch, Math.abs(xnew[e]-x[e])); x[e] = xnew[e]; }
      xPhys = filt(x); iter++; return ch;
    }
    function draw() {
      ctx.fillStyle = css('--paper'); ctx.fillRect(0,0,cv.width,cv.height);
      for (let ex = 0; ex < nelx; ex++) for (let ey = 0; ey < nely; ey++) { ctx.fillStyle = colormap(xPhys[ex*nely+ey]); ctx.fillRect(ex*10, ey*10, 10, 10); }
      // load arrow & supports
      ctx.strokeStyle = css('--accent-2'); ctx.fillStyle = css('--accent-2'); ctx.lineWidth = 3;
      let lx, ly; if (problem === 'mbb') { lx = 0; ly = 0; } else { lx = nelx*10; ly = Math.round(lerp(0, nely, 1-loadX))*10; }
      ctx.beginPath(); ctx.moveTo(lx, ly-40); ctx.lineTo(lx, ly-4); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(lx-7, ly-14); ctx.lineTo(lx, ly); ctx.lineTo(lx+7, ly-14); ctx.fill();
      const ro = root.querySelector('.readout'); if (ro) ro.innerHTML = `iteration <b>${iter}</b> · compliance <b>${compliance.toFixed(2)}</b> · volume <b>${(xPhys.reduce((a,b)=>a+b,0)/xPhys.length*100).toFixed(1)}%</b> ${running ? '· running' : '· converged / stopped'}`;
    }
    function loop() { if (!running) return; const ch = step(); draw(); if (ch < 0.01 || iter >= 120) { running = false; draw(); return; } setTimeout(loop, 0); }
    function restart() { running = false; buildFilter(); setup(); draw(); running = true; setTimeout(loop, 30); }
    regRedraw(draw);
    bind(root, 'to-vol', v => { volfrac = v; restart(); });
    bind(root, 'to-rmin', v => { rmin = v; restart(); });
    bind(root, 'to-load', v => { loadX = v; restart(); });
    root.querySelector('#to-prob').addEventListener('change', e => { problem = e.target.value; restart(); });
    root.querySelector('#to-run').addEventListener('click', restart);
    cv.addEventListener('click', ev => { // click sets cantilever load height
      if (problem !== 'cant') return; const r = cv.getBoundingClientRect(); loadX = 1 - (ev.clientY - r.top)/r.height;
      const s = root.querySelector('#to-load'); s.value = loadX.toFixed(2); s.dispatchEvent(new Event('input'));
    });
    restart();
  }

  /* ---------------- 2. Variable-density lattice with overhang check ---------------- */
  function demoLattice(root) {
    const cv = root.querySelector('canvas'), ctx = cv.getContext('2d'); cv.width = 720; cv.height = 360;
    let cells = 12, grade = 0.6, angle = 45, build = 0, hover = null;
    function draw() {
      ctx.fillStyle = css('--paper'); ctx.fillRect(0,0,cv.width,cv.height);
      const W = cv.width, Hh = cv.height, cols = cells*3, cw = W/cols, ch = Hh/cells; let bad = 0, tot = 0;
      const bdir = [Math.sin(build*Math.PI/180), -Math.cos(build*Math.PI/180)]; // "up" in build frame
      for (let i = 0; i < cols; i++) for (let j = 0; j < cells; j++) {
        const x0 = i*cw, y0 = j*ch, cx = x0+cw/2, cy = y0+ch/2;
        // density field: graded left->right and toward bottom (load path), 0.15..0.95
        const rho = 0.15 + 0.8*Math.pow(0.5*(i/cols) + 0.5*(1 - j/cells), 1/(0.2+grade*2));
        const t = 1.5 + rho*6; // strut thickness
        const struts = [[x0,y0,x0+cw,y0+ch],[x0+cw,y0,x0,y0+ch],[x0,y0,x0,y0+ch]]; if (j === 0) struts.push([x0,y0,x0+cw,y0]);
        for (const s of struts) {
          const dx = s[2]-s[0], dy = s[3]-s[1], L = Math.hypot(dx,dy);
          // angle between strut and build direction (unsigned)
          const cos = Math.abs((dx*bdir[0] + dy*bdir[1])/L), a = Math.acos(Math.min(1,cos))*180/Math.PI; // 0 = vertical
          const unsupported = a > angle + 0.5; tot++; if (unsupported) bad++;
          ctx.strokeStyle = unsupported ? css('--accent-2') : colormap(0.3 + rho*0.7); ctx.lineWidth = t; ctx.lineCap = 'round';
          ctx.beginPath(); ctx.moveTo(s[0],s[1]); ctx.lineTo(s[2],s[3]); ctx.stroke();
        }
        if (hover && hover[0] === i && hover[1] === j) { ctx.strokeStyle = css('--ok'); ctx.lineWidth = 2; ctx.strokeRect(x0+1,y0+1,cw-2,ch-2);
          const ro = root.querySelector('.readout'); ro.innerHTML = `cell (${i},${j}) · relative density <b>${rho.toFixed(2)}</b> · strut width <b>${t.toFixed(1)} px</b>`; }
      }
      // build direction arrow
      ctx.save(); ctx.translate(W-40, 44); ctx.rotate(build*Math.PI/180); ctx.strokeStyle = css('--ink'); ctx.fillStyle = css('--ink'); ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(0,22); ctx.lineTo(0,-18); ctx.stroke(); ctx.beginPath(); ctx.moveTo(-6,-10); ctx.lineTo(0,-22); ctx.lineTo(6,-10); ctx.fill(); ctx.restore();
      ctx.fillStyle = css('--ink-3'); ctx.font = '11px monospace'; ctx.fillText('build', W-54, 78);
      if (!hover) root.querySelector('.readout').innerHTML = `struts exceeding ${angle}° overhang: <b>${bad}</b> of ${tot} (<b>${(100*bad/tot).toFixed(0)}%</b>) — shown in orange, would need supports`;
    }
    regRedraw(draw);
    bind(root, 'la-cells', v => { cells = v; draw(); });
    bind(root, 'la-grade', v => { grade = v; draw(); });
    bind(root, 'la-angle', v => { angle = v; draw(); });
    bind(root, 'la-build', v => { build = v; draw(); });
    cv.addEventListener('mousemove', e => { const r = cv.getBoundingClientRect(); const x = (e.clientX-r.left)/r.width*cv.width, y = (e.clientY-r.top)/r.height*cv.height;
      hover = [Math.floor(x/(cv.width/(cells*3))), Math.floor(y/(cv.height/cells))]; draw(); });
    cv.addEventListener('mouseleave', () => { hover = null; draw(); });
    draw();
  }

  /* ---------------- 3. Paintable heat sink: steady conduction with volumetric heating ---------------- */
  function demoHeat(root) {
    const cv = root.querySelector('canvas'), ctx = cv.getContext('2d'); const N = 60, M = 36, S = 10; cv.width = N*S; cv.height = M*S;
    const mat = new Uint8Array(N*M), T = new Float64Array(N*M); let kRatio = 50, q = 1, painting = false, erase = false, hoverIdx = -1;
    // initial: a spine + three fins
    for (let i = 0; i < N; i++) mat[(M-1)*N+i] = 1;
    for (const fx of [10, 30, 50]) for (let j = 8; j < M; j++) mat[j*N+fx] = 1;
    function solve(iters) { // Gauss–Seidel with harmonic-mean conductivity; bottom edge = heat sink at T=0, others insulated, uniform heat generation in void
      const k = (idx) => mat[idx] ? kRatio : 1;
      for (let it = 0; it < iters; it++) for (let j = 0; j < M; j++) for (let i = 0; i < N; i++) {
        const idx = j*N+i; if (j === M-1 && mat[idx]) { T[idx] = 0; continue; }
        let num = 0, den = 0; const kc = k(idx);
        const nb = [[i-1,j],[i+1,j],[i,j-1],[i,j+1]];
        for (const [a,b] of nb) { if (a < 0 || a >= N || b < 0 || b >= M) continue; const n = b*N+a; const kk = 2*kc*k(n)/(kc+k(n)); num += kk*T[n]; den += kk; }
        if (j === M-1) { den += 2*kc; } // sink below the whole bottom row
        const src = mat[idx] ? 0 : q; T[idx] = (num + src)/den;
      }
    }
    function draw() {
      let Tmax = 0; for (let i = 0; i < T.length; i++) Tmax = Math.max(Tmax, T[i]);
      for (let j = 0; j < M; j++) for (let i = 0; i < N; i++) { const idx = j*N+i;
        ctx.fillStyle = heatmap(T[idx]/(Tmax||1)); ctx.fillRect(i*S, j*S, S, S);
        if (mat[idx]) { ctx.fillStyle = 'rgba(22,25,29,.55)'; ctx.fillRect(i*S+1, j*S+1, S-2, S-2); } }
      ctx.strokeStyle = css('--accent-2'); ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, cv.height-1); ctx.lineTo(cv.width, cv.height-1); ctx.stroke();
      let frac = 0; for (let i = 0; i < mat.length; i++) frac += mat[i];
      const ro = root.querySelector('.readout');
      ro.innerHTML = `peak temperature <b>${Tmax.toFixed(1)}</b> (relative) · conductive material <b>${(100*frac/mat.length).toFixed(1)}%</b>` + (hoverIdx >= 0 ? ` · cell T = <b>${T[hoverIdx].toFixed(1)}</b>` : '');
    }
    let timer = null; function recompute() { solve(120); draw(); }
    function paintAt(e) { const r = cv.getBoundingClientRect(); const i = Math.floor((e.clientX-r.left)/r.width*N), j = Math.floor((e.clientY-r.top)/r.height*M);
      if (i < 0 || j < 0 || i >= N || j >= M) return; for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) { const x = i+a, y = j+b; if (x>=0&&y>=0&&x<N&&y<M) mat[y*N+x] = erase ? 0 : 1; }
      clearTimeout(timer); timer = setTimeout(recompute, 10); }
    cv.addEventListener('mousedown', e => { painting = true; erase = e.shiftKey || e.button === 2; paintAt(e); });
    cv.addEventListener('mousemove', e => { const r = cv.getBoundingClientRect(); const i = Math.floor((e.clientX-r.left)/r.width*N), j = Math.floor((e.clientY-r.top)/r.height*M); hoverIdx = (i>=0&&j>=0&&i<N&&j<M)? j*N+i : -1; if (painting) paintAt(e); else draw(); });
    window.addEventListener('mouseup', () => painting = false); cv.addEventListener('contextmenu', e => e.preventDefault());
    cv.addEventListener('touchstart', e => { painting = true; paintAt(e.touches[0]); e.preventDefault(); }, {passive:false});
    cv.addEventListener('touchmove', e => { paintAt(e.touches[0]); e.preventDefault(); }, {passive:false});
    regRedraw(draw);
    bind(root, 'ht-k', v => { kRatio = v; recompute(); });
    root.querySelector('#ht-erase').addEventListener('change', e => erase = e.target.checked);
    root.querySelector('#ht-clear').addEventListener('click', () => { mat.fill(0); for (let i = 0; i < N; i++) mat[(M-1)*N+i] = 1; T.fill(0); solve(400); draw(); });
    solve(400); draw();
  }

  /* ---------------- 4. Process map: kNN classifier on synthetic LPBF data ---------------- */
  function demoProcess(root) {
    const cv = root.querySelector('canvas'), ctx = cv.getContext('2d'); cv.width = 720; cv.height = 420;
    const pad = { l: 56, r: 16, t: 14, b: 42 }, W = cv.width - pad.l - pad.r, H = cv.height - pad.t - pad.b;
    const Pmin = 100, Pmax = 400, Vmin = 200, Vmax = 2000; // W, mm/s
    let seed = 7; const rnd = () => { seed = (seed*1664525 + 1013904223) % 4294967296; return seed/4294967296; };
    const gauss = () => { const u = rnd() || 1e-9, v = rnd(); return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v); };
    const pts = []; const h = 0.1, t = 0.03; // hatch mm, layer mm
    const label = (P, v) => { const E = P/(v*h*t); if (E < 40) return 0; if (E > 120) return 2; return 1; }; // 0 lack of fusion, 1 dense, 2 keyhole
    const names = ['Lack of fusion', 'Dense', 'Keyhole porosity'], cols = ['#8fb3dd', '#2f7d5b', '#c2562b'];
    for (let i = 0; i < 160; i++) { const P = Pmin + rnd()*(Pmax-Pmin), v = Vmin + rnd()*(Vmax-Vmin); let l = label(P, v); if (rnd() < 0.08) l = (l + 1 + Math.floor(rnd()*2)) % 3; pts.push({P, v, l}); }
    let k = 7, hover = null, showE = true;
    const X = (v) => pad.l + (v-Vmin)/(Vmax-Vmin)*W, Y = (P) => pad.t + H - (P-Pmin)/(Pmax-Pmin)*H;
    function knn(P, v) { const d = pts.map(p => ({ d: Math.hypot((p.P-P)/(Pmax-Pmin), (p.v-v)/(Vmax-Vmin)), l: p.l })).sort((a,b)=>a.d-b.d).slice(0,k);
      const c = [0,0,0]; d.forEach(e => c[e.l]++); const m = Math.max(...c); return { l: c.indexOf(m), conf: m/k }; }
    function draw() {
      ctx.fillStyle = css('--paper'); ctx.fillRect(0,0,cv.width,cv.height);
      const g = 6; for (let x = 0; x < W; x += g) for (let y = 0; y < H; y += g) { const v = Vmin + x/W*(Vmax-Vmin), P = Pmax - y/H*(Pmax-Pmin); const r = knn(P, v);
        ctx.fillStyle = cols[r.l]; ctx.globalAlpha = 0.12 + 0.25*r.conf; ctx.fillRect(pad.l+x, pad.t+y, g, g); }
      ctx.globalAlpha = 1;
      if (showE) { ctx.strokeStyle = css('--ink-3'); ctx.setLineDash([4,4]); ctx.lineWidth = 1; for (const E of [40, 120]) { ctx.beginPath(); let first = true;
        for (let v = Vmin; v <= Vmax; v += 10) { const P = E*v*h*t; if (P < Pmin || P > Pmax) { first = true; continue; } if (first) { ctx.moveTo(X(v), Y(P)); first = false; } else ctx.lineTo(X(v), Y(P)); } ctx.stroke(); } ctx.setLineDash([]); }
      pts.forEach((p, i) => { ctx.beginPath(); ctx.arc(X(p.v), Y(p.P), hover === i ? 6 : 4, 0, 7); ctx.fillStyle = cols[p.l]; ctx.fill(); ctx.strokeStyle = css('--paper'); ctx.lineWidth = 1; ctx.stroke(); });
      // axes
      ctx.strokeStyle = css('--rule'); ctx.lineWidth = 1; ctx.strokeRect(pad.l, pad.t, W, H);
      ctx.fillStyle = css('--ink-3'); ctx.font = '12px monospace'; ctx.textAlign = 'center';
      for (let v = Vmin; v <= Vmax; v += 400) ctx.fillText(v, X(v), cv.height - 22); ctx.fillText('scan speed (mm/s)', pad.l + W/2, cv.height - 6);
      ctx.textAlign = 'right'; for (let P = Pmin; P <= Pmax; P += 100) ctx.fillText(P, pad.l - 8, Y(P) + 4);
      ctx.save(); ctx.translate(14, pad.t + H/2); ctx.rotate(-Math.PI/2); ctx.textAlign = 'center'; ctx.fillText('laser power (W)', 0, 0); ctx.restore();
      ctx.textAlign = 'left'; names.forEach((n, i) => { ctx.fillStyle = cols[i]; ctx.fillRect(pad.l + 10 + i*150, pad.t + 10, 10, 10); ctx.fillStyle = css('--ink-2'); ctx.fillText(n, pad.l + 26 + i*150, pad.t + 19); });
      const ro = root.querySelector('.readout');
      if (hover !== null) { const p = pts[hover]; ro.innerHTML = `P = <b>${p.P.toFixed(0)} W</b>, v = <b>${p.v.toFixed(0)} mm/s</b>, E<sub>v</sub> = <b>${(p.P/(p.v*h*t)).toFixed(0)} J/mm³</b> → ${names[p.l]}`; }
      else ro.innerHTML = `hover a build to inspect it · k = <b>${k}</b> · dashed lines: E<sub>v</sub> = 40 and 120 J/mm³ (h = 0.1 mm, t = 30 µm)`;
    }
    regRedraw(draw);
    cv.addEventListener('mousemove', e => { const r = cv.getBoundingClientRect(); const mx = (e.clientX-r.left)/r.width*cv.width, my = (e.clientY-r.top)/r.height*cv.height; let best = null, bd = 10;
      pts.forEach((p, i) => { const d = Math.hypot(X(p.v)-mx, Y(p.P)-my); if (d < bd) { bd = d; best = i; } }); if (best !== hover) { hover = best; draw(); } });
    cv.addEventListener('mouseleave', () => { hover = null; draw(); });
    bind(root, 'pm-k', v => { k = v; draw(); });
    root.querySelector('#pm-e').addEventListener('change', e => { showE = e.target.checked; draw(); });
    draw();
  }

  /* ---------------- 5. Cranial defect reconstruction by mirroring ---------------- */
  function demoCranial(root) {
    const cv = root.querySelector('canvas'), ctx = cv.getContext('2d'); cv.width = 720; cv.height = 400;
    let defAng = 40, defSize = 45, thick = 14, show = 'implant';
    const cx = 360, cy = 215, rx = 175, ry = 150;
    const skullR = (a) => { // slightly asymmetric, non-elliptical outline
      const r = 1 + 0.025*Math.cos(3*a) + 0.02*Math.sin(2*a) + 0.012*Math.cos(5*a + 1); return r; };
    const pt = (a, r) => [cx + rx*r*Math.cos(a), cy + ry*r*Math.sin(a)];
    function draw() {
      ctx.fillStyle = css('--paper'); ctx.fillRect(0,0,cv.width,cv.height);
      const a0 = (-90 + defAng - defSize/2)*Math.PI/180, a1 = (-90 + defAng + defSize/2)*Math.PI/180;
      const inDefect = (a) => { let d = a - (-90+defAng)*Math.PI/180; d = Math.atan2(Math.sin(d), Math.cos(d)); return Math.abs(d) < defSize/2*Math.PI/180; };
      // bone (skull shell) excluding defect
      ctx.fillStyle = css('--paper-2'); ctx.strokeStyle = css('--ink-2'); ctx.lineWidth = 1.5;
      const ring = (filter, fill, stroke, mirrored) => { ctx.beginPath(); let started = false;
        for (let i = 0; i <= 720; i++) { const a = i/720*2*Math.PI; const use = filter(a); const aa = mirrored ? Math.PI - a : a; const r = skullR(aa); // mirror: sample from contralateral side
          if (!use) { started = false; continue; } const [x,y] = pt(a, r); if (!started) { ctx.moveTo(x,y); started = true; } else ctx.lineTo(x,y); }
        ctx.lineWidth = thick; ctx.strokeStyle = stroke; ctx.lineCap = 'butt'; ctx.stroke(); };
      ring(a => !inDefect(a), null, css('--ink-2'), false);
      // midline
      ctx.strokeStyle = css('--ink-3'); ctx.setLineDash([5,5]); ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(cx, 20); ctx.lineTo(cx, cv.height-20); ctx.stroke(); ctx.setLineDash([]);
      if (show !== 'defect') ring(a => inDefect(a), null, css('--accent-2'), true);
      if (show === 'mold') { // negative mold: a block minus the implant
        ctx.globalAlpha = .9; ctx.fillStyle = css('--accent'); ctx.beginPath();
        const [x0,y0] = pt(a0, 1.35), [x1,y1] = pt(a1, 1.35);
        ctx.moveTo(x0,y0); for (let i = 0; i <= 60; i++) { const a = a0 + (a1-a0)*i/60; const [x,y] = pt(a, skullR(Math.PI-a)+thick/2/rx+0.02); ctx.lineTo(x,y); }
        ctx.lineTo(x1,y1); ctx.closePath(); ctx.fill(); ctx.globalAlpha = 1; }
      // labels
      ctx.fillStyle = css('--ink-3'); ctx.font = '12px monospace'; ctx.textAlign = 'center'; ctx.fillText('midline', cx, 16);
      ctx.fillStyle = css('--ink-2'); ctx.fillText('intact side (template)', cx - 160, cv.height - 10); ctx.fillText('defect side', cx + 160, cv.height - 10);
      const span = defSize*Math.PI/180 * (rx+ry)/2 * 1.0;
      root.querySelector('.readout').innerHTML = `defect arc <b>${defSize}°</b> ≈ <b>${span.toFixed(0)} px</b> along the outer table · implant thickness <b>${thick} px</b> · reconstructed by sampling the mirror-image radius r(π − θ) from the intact side`;
    }
    regRedraw(draw);
    bind(root, 'cr-ang', v => { defAng = v; draw(); });
    bind(root, 'cr-size', v => { defSize = v; draw(); });
    bind(root, 'cr-thick', v => { thick = v; draw(); });
    root.querySelector('#cr-show').addEventListener('change', e => { show = e.target.value; draw(); });
    draw();
  }


  /* ---------------- 6. SLM process–quality: 3D convex-hull reasonableness check (Hertlein et al., Additive Manufacturing 2020, Sec. 2.4) ---------------- */
  function demoHull(root) {
    // Hull of the completed training data for UTS in build direction (MPa), hardness (HRB), relative density (%),
    // reconstructed from the paper's Fig. 8 orthographic views. Training data themselves are not published.
    const V = [[555,94,97.1],[686.8,94.7,95.6],[617,104.3,97.6],[612,45,99.1],[593.5,94.1,80.5],[610,89.8,81.6],[580,61.5,100.7],[625,88,100.3],[600,98,100.5]];
    const F = [[5,1,3],[5,4,1],[5,3,4],[6,8,0],[6,0,4],[6,4,3],[7,3,1],[7,1,8],[7,6,3],[7,8,6],[2,1,4],[2,8,1],[2,4,0],[2,0,8]];
    const LO = [555,45,80.5], HI = [686.8,104.3,100.7];           // min–max scaling range (Eq. 5)
    const AX = [[540,700],[30,120],[75,102]];                       // plotted axis ranges (as in Fig. 8)
    const NAMES = ['UTS, build direction (MPa)','Hardness (HRB)','Relative density (%)'];
    const cv = root.querySelector('canvas'), ctx = cv.getContext('2d'); cv.width = 900; cv.height = 560;
    let yaw = -0.75, pitch = 0.42, obs = [675,60,80], w = [5,1,1], drag = null;
    const sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]], dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2], add=(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]], mul=(a,k)=>[a[0]*k,a[1]*k,a[2]*k];
    const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
    const NRM = F.map(f => cross(sub(V[f[1]],V[f[0]]), sub(V[f[2]],V[f[0]])));
    const inside = p => F.every((f,i) => dot(NRM[i], sub(p, V[f[0]])) <= 1e-9);
    function closestTri(p, a, b, c) {                               // Ericson, Real-Time Collision Detection 5.1.5
      const ab=sub(b,a), ac=sub(c,a), ap=sub(p,a), d1=dot(ab,ap), d2=dot(ac,ap); if (d1<=0&&d2<=0) return a;
      const bp=sub(p,b), d3=dot(ab,bp), d4=dot(ac,bp); if (d3>=0&&d4<=d3) return b;
      const vc=d1*d4-d3*d2; if (vc<=0&&d1>=0&&d3<=0) return add(a,mul(ab,d1/(d1-d3)));
      const cp=sub(p,c), d5=dot(ab,cp), d6=dot(ac,cp); if (d6>=0&&d5<=d6) return c;
      const vb=d5*d2-d1*d6; if (vb<=0&&d2>=0&&d6<=0) return add(a,mul(ac,d2/(d2-d6)));
      const va=d3*d6-d5*d4; if (va<=0&&(d4-d3)>=0&&(d5-d6)>=0) return add(b,mul(sub(c,b),(d4-d3)/((d4-d3)+(d5-d6))));
      const den=1/(va+vb+vc); return add(a, add(mul(ab,vb*den), mul(ac,vc*den)));
    }
    // Eq. 6: minimise sqrt(sum w_i (g_i - p_i)^2) over points g in the hull, in min–max scaled units.
    function recommend(p) {
      const T = x => x.map((v,i) => Math.sqrt(w[i])*(v-LO[i])/(HI[i]-LO[i])), Ti = y => y.map((v,i) => y[i]/Math.sqrt(w[i])*(HI[i]-LO[i])+LO[i]);
      const VT = V.map(T), pt = T(p); let best=null, bd=1e9;
      for (const f of F) { const q = closestTri(pt, VT[f[0]], VT[f[1]], VT[f[2]]), d = Math.hypot(...sub(q,pt)); if (d < bd) { bd=d; best=q; } }
      return { g: Ti(best), d: bd };
    }
    const nz = (x,i) => ((x-AX[i][0])/(AX[i][1]-AX[i][0]) - 0.5) * 2;          // to [-1,1]
    function proj(x) {      // data -> screen; axes: X=UTS, Y=density (up), Z=hardness
      let X = nz(x[0],0)*1.25, Y = nz(x[2],2)*0.8, Z = nz(x[1],1)*1.0;
      const cy=Math.cos(yaw), sy=Math.sin(yaw), cp=Math.cos(pitch), sp=Math.sin(pitch);
      let x1 = X*cy - Z*sy, z1 = X*sy + Z*cy; let y1 = Y*cp - z1*sp, z2 = Y*sp + z1*cp;
      const s = 175; return [cv.width/2 + x1*s, cv.height/2 + 10 - y1*s, z2];
    }
    function arrow(a, b, col) { ctx.strokeStyle=col; ctx.fillStyle=col; ctx.lineWidth=2; ctx.beginPath(); ctx.moveTo(a[0],a[1]); ctx.lineTo(b[0],b[1]); ctx.stroke();
      const an=Math.atan2(b[1]-a[1],b[0]-a[0]); ctx.beginPath(); ctx.moveTo(b[0],b[1]); ctx.lineTo(b[0]-11*Math.cos(an-0.35),b[1]-11*Math.sin(an-0.35)); ctx.lineTo(b[0]-11*Math.cos(an+0.35),b[1]-11*Math.sin(an+0.35)); ctx.fill(); }
    function draw() {
      const ink=css('--ink'), ink3=css('--ink-3'), rule=css('--rule'), acc=css('--accent'), acc2=css('--accent-2'), ok=css('--ok');
      ctx.fillStyle = css('--paper'); ctx.fillRect(0,0,cv.width,cv.height);
      // bounding box + ticks
      const c = [AX[0][0],AX[1][0],AX[2][0]], C=[AX[0][1],AX[1][1],AX[2][1]];
      const corners=[]; for (const a of [c[0],C[0]]) for (const b of [c[1],C[1]]) for (const d of [c[2],C[2]]) corners.push([a,b,d]);
      ctx.strokeStyle=rule; ctx.lineWidth=1;
      for (let i=0;i<8;i++) for (let j=i+1;j<8;j++) { const diff=[0,1,2].filter(k=>corners[i][k]!==corners[j][k]).length; if (diff===1) { const a=proj(corners[i]), b=proj(corners[j]); ctx.beginPath(); ctx.moveTo(a[0],a[1]); ctx.lineTo(b[0],b[1]); ctx.stroke(); } }
      // ticks on the outermost visible edge of each axis, labels pushed away from the box centre
      const ctr = proj([(c[0]+C[0])/2,(c[1]+C[1])/2,(c[2]+C[2])/2]);
      const TICKS = [[560,600,640,680],[40,60,80,100,120],[80,90,100]], LBL=['UTS, build dir. (MPa)','Hardness (HRB)','Density (%)'];
      for (let k=0;k<3;k++) {
        const o=[0,1,2].filter(i=>i!==k); let best=null;
        for (const u of [c[o[0]],C[o[0]]]) for (const v of [c[o[1]],C[o[1]]]) {
          const m=[0,0,0]; m[k]=(c[k]+C[k])/2; m[o[0]]=u; m[o[1]]=v; const q=proj(m);
          const score = k===2 ? -q[0] : q[1]; if (!best || score>best.score) best={score,u,v,q};
        }
        let dx=best.q[0]-ctr[0], dy=best.q[1]-ctr[1]; const L=Math.hypot(dx,dy)||1; dx/=L; dy/=L;
        ctx.fillStyle=ink3; ctx.font='11px ui-monospace,monospace'; ctx.textAlign='center';
        for (const t of TICKS[k]) { const m=[0,0,0]; m[k]=t; m[o[0]]=best.u; m[o[1]]=best.v; const q=proj(m); ctx.fillText(t, q[0]+dx*16, q[1]+dy*16+4); }
        ctx.fillStyle=css('--ink-2'); ctx.font='12px system-ui,sans-serif'; ctx.fillText(LBL[k], best.q[0]+dx*58, best.q[1]+dy*58+10);
      }
      // hull faces, painter's order
      const P = V.map(proj);
      const order = F.map((f,i)=>[i,(P[f[0]][2]+P[f[1]][2]+P[f[2]][2])/3]).sort((a,b)=>b[1]-a[1]);
      for (const [i] of order) { const f=F[i]; ctx.beginPath(); ctx.moveTo(P[f[0]][0],P[f[0]][1]); ctx.lineTo(P[f[1]][0],P[f[1]][1]); ctx.lineTo(P[f[2]][0],P[f[2]][1]); ctx.closePath();
        ctx.fillStyle = acc; ctx.globalAlpha = 0.13; ctx.fill(); ctx.globalAlpha = 0.75; ctx.strokeStyle = acc; ctx.lineWidth = 1; ctx.stroke(); ctx.globalAlpha = 1; }
      for (const p of P) { ctx.beginPath(); ctx.arc(p[0],p[1],3,0,7); ctx.fillStyle=acc; ctx.fill(); }
      // observation and recommendation
      const o = proj(obs), isIn = inside(obs), ro = root.querySelector('.readout');
      const fmt = x => `(${x[0].toFixed(0)} MPa, ${x[1].toFixed(0)} HRB, ${x[2].toFixed(0)}%)`;
      if (isIn) {
        ctx.beginPath(); ctx.arc(o[0],o[1],7,0,7); ctx.fillStyle=ok; ctx.fill();
        ro.innerHTML = `Target ${fmt(obs)} lies <b>inside</b> the convex hull of the training data, so it is treated as a realistic combination and passed to the network for inference.`;
      } else {
        const r = recommend(obs), g = proj(r.g);
        arrow(o, g, ink3);
        ctx.beginPath(); ctx.arc(o[0],o[1],7,0,7); ctx.fillStyle=acc2; ctx.fill();
        ctx.beginPath(); ctx.arc(g[0],g[1],7,0,7); ctx.fillStyle=ok; ctx.fill(); ctx.strokeStyle=css('--paper'); ctx.lineWidth=2; ctx.stroke();
        ro.innerHTML = `Target ${fmt(obs)} is <b>outside</b> the hull: no training build achieved this combination. Recommended nearest realistic target for weights (${w.join(', ')}): <b>${fmt(r.g)}</b>`;
      }
      ctx.textAlign='left'; ctx.font='12px system-ui,sans-serif';
      [[acc,'Convex hull of completed training data'],[acc2,'Your target (outside)'],[ok,'Realistic / recommended target']].forEach(([col,t],k)=>{ ctx.fillStyle=col; ctx.beginPath(); ctx.arc(22,22+k*20,5,0,7); ctx.fill(); ctx.fillStyle=ink; ctx.fillText(t,34,26+k*20); });
    }
    const ids=['hu-uts','hu-h','hu-d','hu-wu','hu-wh','hu-wd'];
    const sync = () => { const v=ids.map(id=>parseFloat(root.querySelector('#'+id).value)); obs=[v[0],v[1],v[2]]; w=[v[3],v[4],v[5]];
      ids.forEach(id=>{ const out=root.querySelector('output[for="'+id+'"]'); if(out) out.value=root.querySelector('#'+id).value; }); draw(); };
    ids.forEach(id => root.querySelector('#'+id).addEventListener('input', sync));
    root.querySelectorAll('[data-preset]').forEach(b => b.addEventListener('click', () => { const v=b.dataset.preset.split(',').map(Number); ids.forEach((id,k)=>root.querySelector('#'+id).value=v[k]); sync(); }));
    const views = { iso:[-0.75,0.42], top:[0,Math.PI/2-0.001], front:[0,0], side:[-Math.PI/2,0] };
    root.querySelectorAll('[data-view]').forEach(b => b.addEventListener('click', () => { [yaw,pitch]=views[b.dataset.view]; draw(); }));
    cv.addEventListener('pointerdown', e => { drag=[e.clientX,e.clientY,yaw,pitch]; cv.setPointerCapture(e.pointerId); });
    cv.addEventListener('pointermove', e => { if(!drag) return; yaw = drag[2] + (e.clientX-drag[0])*0.01; pitch = Math.max(-1.55, Math.min(1.55, drag[3] + (e.clientY-drag[1])*0.01)); draw(); });
    cv.addEventListener('pointerup', () => drag=null); cv.style.cursor='grab'; cv.style.touchAction='none';
    regRedraw(draw); sync();
  }

  /* ---------------- 7. Learning a new machine: Table 3 / Fig. 10 of Hertlein et al. (experiment 5, hardness) ---------------- */
  function demoLearn(root) {
    const runs = [{mu:78,sd:12.0,k:1.31},{mu:89,sd:9.8,k:0.47},{mu:91,sd:7.7,k:0.41}], truth = 94;
    const cv = root.querySelector('canvas'), ctx = cv.getContext('2d'); cv.width = 900; cv.height = 300; let run = 0;
    function draw() {
      ctx.fillStyle=css('--paper'); ctx.fillRect(0,0,cv.width,cv.height);
      const L=60,R=20,T=20,B=44,W=cv.width-L-R,H=cv.height-T-B, X=v=>L+(v-20)/(140-20)*W, Y=v=>T+H-v/0.055*H;
      ctx.strokeStyle=css('--rule'); ctx.strokeRect(L,T,W,H); ctx.fillStyle=css('--ink-3'); ctx.font='11px ui-monospace,monospace'; ctx.textAlign='center';
      for (let v=20; v<=140; v+=20) ctx.fillText(v, X(v), T+H+16); ctx.fillText('Hardness (HRB)', L+W/2, T+H+36);
      runs.forEach((r,i) => { ctx.beginPath(); for (let v=20; v<=140; v+=0.5) { const y=Math.exp(-0.5*((v-r.mu)/r.sd)**2)/(r.sd*Math.sqrt(2*Math.PI)); v===20?ctx.moveTo(X(v),Y(y)):ctx.lineTo(X(v),Y(y)); }
        ctx.strokeStyle = i===run ? css('--accent') : css('--rule'); ctx.lineWidth = i===run ? 3 : 1.5; ctx.stroke(); });
      ctx.strokeStyle=css('--accent-2'); ctx.setLineDash([5,4]); ctx.beginPath(); ctx.moveTo(X(truth),T); ctx.lineTo(X(truth),T+H); ctx.stroke(); ctx.setLineDash([]);
      ctx.fillStyle=css('--accent-2'); ctx.textAlign='left'; ctx.fillText('measured 94 HRB', X(truth)+6, T+14);
      const r=runs[run]; root.querySelector('.readout').innerHTML = `Training run ${run+1}: predicted μ = <b>${r.mu} HRB</b>, σ = <b>${r.sd}</b>, so the measured value is <b>${r.k} σ</b> from the mean${run?` (after adding ${run===1?'experiments 1–2':'experiments 1–4'} from the new machine)`:' (literature data only)'}.`;
    }
    root.querySelectorAll('[data-run]').forEach(b => b.addEventListener('click', () => { run=+b.dataset.run; root.querySelectorAll('[data-run]').forEach(x=>x.classList.toggle('primary', x===b)); draw(); }));
    regRedraw(draw); draw();
  }

  const demos = { hull: demoHull, learn: demoLearn, to: demoTO, lattice: demoLattice, heat: demoHeat, process: demoProcess, cranial: demoCranial };
  document.querySelectorAll('[data-demo]').forEach(el => { const fn = demos[el.dataset.demo]; if (fn) try { fn(el); } catch (e) { console.error(e); } });

  /* lightbox for figures */
  const lb = document.createElement('figure'); lb.className = 'lb'; lb.innerHTML = '<img alt=""><figcaption></figcaption>'; document.body.appendChild(lb);
  document.querySelectorAll('figure.fig-img .plate, img.zoomable').forEach(el => el.addEventListener('click', () => {
    const img = el.tagName === 'IMG' ? el : el.querySelector('img'); const fc = el.closest('figure') && el.closest('figure').querySelector('figcaption');
    lb.querySelector('img').src = img.dataset.full || img.src; lb.querySelector('figcaption').textContent = fc ? fc.textContent : img.alt; lb.classList.add('on'); }));
  lb.addEventListener('click', () => lb.classList.remove('on')); document.addEventListener('keydown', e => { if (e.key === 'Escape') lb.classList.remove('on'); });

  /* theme toggle */
  const tb = document.getElementById('theme-btn');
  if (tb) tb.addEventListener('click', () => {
    const cur = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', cur); try { localStorage.setItem('theme', cur); } catch (e) {}
    tb.setAttribute('aria-label', cur === 'dark' ? 'Switch to light theme' : 'Switch to dark theme');
    (window.__redraw || []).forEach(f => { try { f(); } catch (e) {} });
  });
  /* mobile menu */
  const mb = document.getElementById('menu-btn'); if (mb) mb.addEventListener('click', () => document.querySelector('nav ul').classList.toggle('open'));
  /* publication filter */
  document.querySelectorAll('.pub-filter').forEach(f => f.querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
    f.querySelectorAll('button').forEach(x => x.classList.toggle('on', x === b)); const k = b.dataset.k;
    document.querySelectorAll('.pub').forEach(p => p.style.display = (k === 'all' || (p.dataset.k || '').split(' ').includes(k)) ? '' : 'none');
    document.querySelectorAll('.pub-year').forEach(y => { let n = y.nextElementSibling, any = false; while (n && n.classList.contains('pub')) { if (n.style.display !== 'none') any = true; n = n.nextElementSibling; } y.style.display = any ? '' : 'none'; });
  })));

  /* tabs */
  document.querySelectorAll('.tabs').forEach(t => t.querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
    t.querySelectorAll('button').forEach(x => x.classList.toggle('on', x === b)); const target = t.parentElement;
    target.querySelectorAll('.pane').forEach(p => p.classList.toggle('on', p.id === b.dataset.pane)); })));
  /* copy buttons */
  document.querySelectorAll('[data-copy]').forEach(b => b.addEventListener('click', async () => { const el = document.getElementById(b.dataset.copy); try { await navigator.clipboard.writeText(el.textContent); b.textContent = 'Copied'; setTimeout(() => b.textContent = 'Copy source', 1500); } catch (e) {} }));
  /* hero lattice */
  const g = document.getElementById('lat'); if (g) { const N = 9, S = 400/N, pts = [], ns = 'http://www.w3.org/2000/svg';
    for (let i = 0; i <= N; i++) { pts[i] = []; for (let j = 0; j <= N; j++) pts[i][j] = [i*S + Math.sin(i*1.7+j*0.9)*4, j*S + Math.cos(i*0.8+j*1.3)*4]; }
    const line = (a,b,w,o) => { const l = document.createElementNS(ns,'line'); l.setAttribute('x1',a[0]); l.setAttribute('y1',a[1]); l.setAttribute('x2',b[0]); l.setAttribute('y2',b[1]); l.setAttribute('stroke-width',w); l.setAttribute('opacity',o); g.appendChild(l); };
    for (let i = 0; i <= N; i++) for (let j = 0; j <= N; j++) { const d = Math.hypot(i/N,(N-j)/N)/Math.SQRT2, w = (2.6-2*d).toFixed(2), o = (1-0.65*d).toFixed(2);
      if (i<N) line(pts[i][j],pts[i+1][j],w,o); if (j<N) line(pts[i][j],pts[i][j+1],w,o); if (i<N&&j<N&&d<0.85) line(pts[i][j],pts[i+1][j+1],w*0.8,o); if (i<N&&j<N&&d<0.55) line(pts[i+1][j],pts[i][j+1],w*0.8,o); } }
  const yr = document.getElementById('yr'); if (yr) yr.textContent = new Date().getFullYear();
})();
