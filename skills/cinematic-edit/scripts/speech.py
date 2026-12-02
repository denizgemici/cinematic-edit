#!/usr/bin/env python3
"""speech.py: tools for editing people who talk (interviews, testimonials,
piece-to-camera, prompted reads). Local only: numpy + the user's ffmpeg.

The method (references/speech.md): keep only the speaker; cut only where every
microphone is silent; prove each piece with a second microphone placed nearer
the other voices (prompter, interviewer, crew).

Sub-commands
  align  A B                   time offset between two recordings of the same
                               moment (B time = A time + offset)
  silence TRACK[@OFF] ...      silences shared by all tracks (OFF = seconds to
                               add to the first track's time to reach this one)
  who    NEAR FAR --offset S   who is talking, every 0.25 s: the speaker (louder
                               on NEAR, e.g. his lav or the camera on him) or
                               someone else (louder on FAR)
  check  PLAN                  runs `who` over every piece of a speech plan
                               (plus its edges) and flags other voices
  snap   PLAN --out NEW        moves every piece edge into the nearest shared
                               silence; reports edges that have none nearby
  coverage WORDS.json SCRIPT   compares a word transcript (Whisper-style JSON)
                               with the script: missing words, repeats, extras
  render PLAN --out FILE       cuts and joins the pieces with short audio fades;
                               optional dialogue clean-up; two-pass loudness

Speech plan (JSON):
  {"sources": {"cam": {"file": "A.mp4", "far": "phone.mov", "far_offset": 0.44}},
   "pieces": [["cam", 6.92, 12.02], ["cam", 14.17, 16.55]],
   "lufs": -16, "clean": true}
  `far` is optional per source; `near` defaults to `file`. Piece times are
  seconds in `file`.

Run `python3 speech.py <command> --help` for options.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import unicodedata

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _common import find_tool  # noqa: E402

SR = 16000
HOP = 160  # 10 ms
_CACHE = {}


def pcm(path, sr=SR):
    """Mono float32 audio of a file (all channels mixed)."""
    key = (os.path.abspath(path), sr)
    if key not in _CACHE:
        p = subprocess.run([find_tool("ffmpeg"), "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(sr),
                            "-f", "f32le", "-"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if p.returncode != 0:
            sys.exit("ERROR: cannot read audio of %s: %s" % (path, p.stderr.decode("utf-8", "replace")[-300:]))
        x = np.frombuffer(p.stdout, np.float32).copy()
        if len(x) < sr // 2:
            sys.exit("ERROR: %s has no audio or less than 0.5 s of it" % path)
        _CACHE[key] = x
    return _CACHE[key]


def env_db(x):
    """Energy in dB per 10 ms frame."""
    n = len(x) // HOP
    if n == 0:
        return np.zeros(0)
    return 20 * np.log10(np.sqrt((x[:n * HOP].reshape(n, HOP) ** 2).mean(1)) + 1e-9)


def shift(e, off, length):
    """Envelope of a track on the first track's clock (10 ms frames), `length` frames long.
    Frames the track does not cover are NaN (unknown, not silence)."""
    k = int(round(off * 100))
    out = np.full(length, np.nan)
    j = np.arange(length)
    src = j + k
    ok = (src >= 0) & (src < len(e))
    out[ok] = e[src[ok]]
    return out


# ---------------------------------------------------------------- align
def align(a, b, max_s=120.0):
    """Offset so that time in B = time in A + offset. Envelope correlation, then sample refinement."""
    ea, eb = env_db(pcm(a)), env_db(pcm(b))

    def norm(e):
        e = np.maximum(e, np.percentile(e, 20))
        return (e - e.mean()) / (e.std() + 1e-9)

    na, nb = norm(ea), norm(eb)
    n = 1
    while n < len(na) + len(nb):
        n *= 2
    m = min(int(max_s * 100), n // 2 - 1)  # larger lags would wrap around the FFT
    c = np.fft.irfft(np.fft.rfft(nb, n) * np.conj(np.fft.rfft(na, n)), n)
    lags = np.concatenate([np.arange(0, m + 1), np.arange(-m, 0)])
    vals = np.concatenate([c[:m + 1], c[n - m:]])
    best = int(lags[np.argmax(vals)])
    score = float(vals.max() / (np.sqrt((na ** 2).sum() * (nb ** 2).sum()) + 1e-9))
    # refine on 4 kHz samples within +-20 ms
    xa, xb = pcm(a, 4000), pcm(b, 4000)
    base = best * 40
    seg = slice(0, min(len(xa), 4000 * 60))
    sa = xa[seg]
    bestr, bestv = 0, -1e18
    for d in range(-80, 81):
        o = base + d
        if o >= 0:
            sb = xb[o:o + len(sa)]
            s2 = sa[:len(sb)]
        else:
            s2 = sa[-o:]
            sb = xb[:len(s2)]
        if len(sb) < 4000:
            continue
        v = float(np.dot(s2[:len(sb)], sb))
        if v > bestv:
            bestv, bestr = v, d
    off = (base + bestr) / 4000.0
    return off, score


# ---------------------------------------------------------------- silence
def parse_track(t):
    if "@" in t:
        p, o = t.rsplit("@", 1)
        try:
            return p, float(o)
        except ValueError:
            pass
    return t, 0.0


def shared_silence(tracks, below=24.0, min_s=0.08):
    """Intervals (first track's seconds) where every track is `below` dB under its own loud level."""
    base = None
    sil = None
    for path, off in tracks:
        e = env_db(pcm(path))
        thr = np.percentile(e, 90) - below
        if base is None:
            base = len(e)
            s = e < thr
        else:
            x = shift(e, off, base)
            # where this track has no audio, the other tracks decide
            s = np.where(np.isnan(x), True, x < thr)
        sil = s if sil is None else (sil & s)
    out, i = [], 0
    while i < len(sil):
        if sil[i]:
            j = i
            while j < len(sil) and sil[j]:
                j += 1
            if (j - i) / 100.0 >= min_s:
                out.append((i / 100.0, j / 100.0))
            i = j
        else:
            i += 1
    return out


# ---------------------------------------------------------------- who
_CAL = {}


def _windows(near, far, offset, win=0.25, voice_db=30.0):
    """Raw near-minus-far level (dB) per window over the whole near file, smoothed over 3 windows."""
    xn, xf = pcm(near), pcm(far)
    ln, lf = np.percentile(env_db(xn), 90), np.percentile(env_db(xf), 90)
    T = np.arange(0.0, len(xn) / SR - win, win)
    d = np.zeros(len(T))
    br = np.zeros(len(T))
    lv = np.full(len(T), -120.0)
    for i, t in enumerate(T):
        sn = xn[int(t * SR):int((t + win) * SR)]
        i0 = int((t + offset) * SR)
        sf = xf[max(0, i0):max(0, i0 + int(win * SR))]
        if len(sn) < 100 or len(sf) < 100:
            continue
        rn = 20 * np.log10(np.sqrt((sn ** 2).mean()) + 1e-9)
        rf = 20 * np.log10(np.sqrt((sf ** 2).mean()) + 1e-9)
        d[i] = rn - rf
        F = np.abs(np.fft.rfft(sn * np.hanning(len(sn))))
        f = np.fft.rfftfreq(len(sn), 1.0 / SR)
        br[i] = np.log(F[f > 3000].sum() / (F[f > 100].sum() + 1e-9) + 1e-6)
        lv[i] = max(rn - ln, rf - lf)
    v = lv > -voice_db
    if v.sum() > 4:
        # z-scored level difference + brightness on the near mic (a close mic keeps the
        # consonants; a voice from across the room arrives dull)
        x = (d - d[v].mean()) / (d[v].std() + 1e-9) + (br - br[v].mean()) / (br[v].std() + 1e-9)
    else:
        x = d
    fill = float(np.median(x[v])) if v.any() else 0.0
    ds = np.convolve(np.where(v, x, fill), np.ones(3) / 3, "same")
    return T, ds, lv, v


def calibrate(near, far, offset, threshold=None):
    """Two-cluster split of near-far levels over every voiced window of the file.
    The speaker (closer to NEAR) is the high cluster; the threshold is the midpoint."""
    key = (near, far, round(offset, 3))
    if key not in _CAL:
        T, ds, lv, v = _windows(near, far, offset)
        x = ds[v]
        c = np.percentile(x, [25, 75]) if len(x) else np.array([0.0, 0.0])
        for _ in range(40):
            lab = np.abs(x[:, None] - c[None]).argmin(1)
            c = np.array([x[lab == k].mean() if (lab == k).any() else c[k] for k in (0, 1)])
        _CAL[key] = (T, ds, lv, v, c)
    T, ds, lv, v, c = _CAL[key]
    thr = float(c.mean()) if threshold is None else threshold
    return T, ds, lv, v, c, thr


def who(near, far, offset, a=0.0, b=None, threshold=None):
    """Per 0.25 s window: 'speaker', 'other' or 'quiet'. Returns (rows, centres, threshold);
    rows = (t, label, score); score = z(near-far dB) + z(near-mic brightness). Built to be cautious: it may flag the speaker,
    it should not let another voice through (see references/speech.md)."""
    T, ds, lv, v, c, thr = calibrate(near, far, offset, threshold)
    b = T[-1] + 0.25 if b is None else b
    rows = []
    for i, t in enumerate(T):
        if t < a - 1e-6 or t + 0.25 > b + 1e-6:
            continue
        lab = "quiet" if not v[i] else ("speaker" if ds[i] >= thr else "other")
        rows.append((round(float(t), 2), lab, round(float(ds[i]), 1)))
    return rows, c, thr


def load_plan(path):
    """Reads and validates a speech plan; paths become absolute (relative to the plan)."""
    try:
        with open(path, encoding="utf-8") as f:
            p = json.load(f)
    except (OSError, ValueError) as e:
        sys.exit("ERROR: cannot read plan %s: %s" % (path, e))
    errs = []
    if not isinstance(p.get("sources"), dict) or not p["sources"]:
        errs.append("'sources' must be a non-empty object")
        p["sources"] = {}
    if not isinstance(p.get("pieces"), list) or not p["pieces"]:
        errs.append("'pieces' must be a non-empty list of [source, in, out]")
        p["pieces"] = []
    base = os.path.dirname(os.path.abspath(path))
    for k, s in p["sources"].items():
        if not isinstance(s, dict) or not s.get("file"):
            errs.append("source %r needs a 'file'" % k)
            continue
        for key in ("file", "near", "far"):
            if s.get(key) and not os.path.isabs(s[key]):
                s[key] = os.path.join(base, s[key])
            if s.get(key) and not os.path.isfile(s[key]):
                errs.append("source %r: %s not found: %s" % (k, key, s[key]))
        s.setdefault("near", s["file"])
    for i, pc in enumerate(p["pieces"]):
        if not (isinstance(pc, list) and len(pc) == 3):
            errs.append("piece %d must be [source, in, out]" % i)
            continue
        src, a, b = pc
        if src not in p["sources"]:
            errs.append("piece %d: unknown source %r" % (i, src))
        if not all(isinstance(v, (int, float)) for v in (a, b)) or not (0 <= a < b):
            errs.append("piece %d: need 0 <= in < out (got %r, %r)" % (i, a, b))
    if errs:
        sys.exit("ERROR in %s:\n  " % path + "\n  ".join(errs))
    return p


def check_plan(p, edge=0.3, threshold=None):
    rows = []
    for i, (src, a, b) in enumerate(p["pieces"]):
        s = p["sources"][src]
        if not s.get("far"):
            rows.append((i, src, a, b, "UNCHECKED", "no far microphone for this source"))
            continue
        w, c, thr = who(s["near"], s["far"], float(s.get("far_offset", 0.0)), a - edge, b + edge, threshold)
        if c[1] - c[0] < 1.0:
            rows.append((i, src, a, b, "UNCHECKED", "near and far voices do not separate (%.2f): check by ear" % (c[1] - c[0])))
            continue
        bad = [x for x in w if x[1] == "other"]
        inside = [x for x in bad if a <= x[0] and x[0] + 0.25 <= b]
        edges = [x for x in bad if not (a <= x[0] and x[0] + 0.25 <= b)]
        full = [x for x in w if a <= x[0] and x[0] + 0.25 <= b]
        if not full:
            rows.append((i, src, a, b, "UNCHECKED", "shorter than one 0.25 s window: listen"))
            continue
        runs, r = [], []
        for x in w:
            if a <= x[0] and x[0] + 0.25 <= b and x[1] == "other":
                r.append(x[0])
            else:
                if len(r) >= 2:
                    runs.append(r)
                r = []
        if len(r) >= 2:
            runs.append(r)
        if runs:
            rows.append((i, src, a, b, "FAIL", "other voice inside: " + ", ".join("%.2f-%.2f" % (q[0], q[-1] + 0.25) for q in runs)))
        elif inside:
            rows.append((i, src, a, b, "WARN", "single dull window(s), listen at " + ", ".join("%.2f" % x[0] for x in inside)))
        elif edges:
            rows.append((i, src, a, b, "WARN", "other voice within %.1f s of an edge at " % edge
                         + ", ".join("%.2f" % x[0] for x in edges)))
        else:
            rows.append((i, src, a, b, "PASS", ""))
    return rows


# ---------------------------------------------------------------- snap
def snap_plan(p, reach=0.6, pad_in=0.08, pad_out=0.15):
    newp = json.loads(json.dumps(p))
    notes = []
    cache = {}
    for i, (src, a, b) in enumerate(p["pieces"]):
        s = p["sources"][src]
        if src not in cache:
            tr = [(s["near"], 0.0)]
            if s.get("far"):
                tr.append((s["far"], float(s.get("far_offset", 0.0))))
            cache[src] = shared_silence(tr)
        gaps = cache[src]
        na, nb = a, b
        # in point: inside a silence already, or a silence that ends near a (speech starts after it)
        inside = [g for g in gaps if g[0] <= a <= g[1]]
        ins = [g for g in gaps if abs(g[1] - a) <= reach]
        if inside and inside[0][1] - a > reach:
            pass  # already in a long silence; leave it
        elif inside or ins:
            g = inside[0] if inside else min(ins, key=lambda g: abs(g[1] - a))
            na = max(g[0], g[1] - pad_in)
        else:
            notes.append("piece %d: no shared silence within %.1f s of in %.2f" % (i, reach, a))
        inside = [g for g in gaps if g[0] <= b <= g[1]]
        outs = [g for g in gaps if abs(g[0] - b) <= reach]
        if inside and b - inside[0][0] > reach:
            pass
        elif inside or outs:
            g = inside[0] if inside else min(outs, key=lambda g: abs(g[0] - b))
            nb = min(g[1], g[0] + pad_out)
        else:
            notes.append("piece %d: no shared silence within %.1f s of out %.2f" % (i, reach, b))
        if nb - na < 0.1:
            notes.append("piece %d: snapping would leave %.2f s; kept as it was" % (i, nb - na))
            na, nb = a, b
        newp["pieces"][i] = [src, round(na, 3), round(nb, 3)]
    prev = {}
    for i, (src, a, b) in enumerate(newp["pieces"]):
        for j, (s2, a2, b2) in prev.items():
            if s2 == src and a < b2 and a2 < b:
                notes.append("pieces %d and %d overlap in %s (%.2f-%.2f)" % (j, i, src, max(a, a2), min(b, b2)))
        prev[i] = (src, a, b)
    return newp, notes


# ---------------------------------------------------------------- coverage
TURKIC = ("tr", "az")


def words_of(text, lang=None):
    t = unicodedata.normalize("NFC", text)
    if lang in TURKIC:
        t = t.replace("I", "\u0131").replace("\u0130", "i")  # dotless I -> ı, dotted İ -> i
    t = t.lower().replace("\u0307", "")  # 'İ'.lower() leaves a combining dot outside Turkish rules
    t = t.replace("\u2019", "'")
    return re.findall(r"[^\W_]+(?:'[^\W_]+)?", t)


def guess_lang(text):
    return "tr" if re.search("[\u011f\u011e\u0131\u0130\u015f\u015e]", text) else None


def load_words(path, lang=None):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    seq = []
    segs = d.get("segments", d if isinstance(d, list) else [])
    for s in segs:
        if "words" in s:
            for w in s["words"]:
                for x in words_of(w.get("word", ""), lang):
                    seq.append((x, w.get("start", s.get("start"))))
        else:
            for x in words_of(s.get("text", ""), lang):
                seq.append((x, s.get("start")))
    if not seq and "text" in d:
        seq = [(x, None) for x in words_of(d["text"], lang)]
    return seq


def coverage(heard, script):
    """Edit-distance alignment of word lists; returns (missing, extra, repeats)."""
    h = [w for w, _ in heard]
    n, m = len(script), len(h)
    D = np.zeros((n + 1, m + 1), np.int32)
    D[:, 0] = np.arange(n + 1)
    D[0, :] = np.arange(m + 1)
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            c = 0 if script[i - 1] == h[j - 1] else 1
            D[i, j] = min(D[i - 1, j] + 1, D[i, j - 1] + 1, D[i - 1, j - 1] + c)
    i, j = n, m
    missing, extra = [], []
    while i > 0 or j > 0:
        if i > 0 and j > 0 and D[i, j] == D[i - 1, j - 1] + (0 if script[i - 1] == h[j - 1] else 1):
            if script[i - 1] != h[j - 1]:
                missing.append(script[i - 1])
                extra.append(heard[j - 1])
            i, j = i - 1, j - 1
        elif i > 0 and D[i, j] == D[i - 1, j] + 1:
            missing.append(script[i - 1])
            i -= 1
        else:
            extra.append(heard[j - 1])
            j -= 1
    missing.reverse()
    extra.reverse()
    def doubled_in_script(seq):
        L = len(seq)
        return any(script[k:k + L] == seq and script[k - L:k] == seq for k in range(L, len(script) - L + 1))

    repeats = []
    for L in (1, 2, 3, 4):
        for k in range(L, len(h) - L + 1):
            if h[k:k + L] == h[k - L:k] and not doubled_in_script(h[k:k + L]):
                repeats.append((" ".join(h[k:k + L]), heard[k][1]))
    return missing, extra, repeats, int(D[n, m])


# ---------------------------------------------------------------- render
CLEAN = ("highpass=f=80,afftdn=nr=18:nf=-44:tn=1,"
         "equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.0:g=2,"
         "acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2")


HDR_TRC = ("arib-std-b67", "smpte2084")
TONEMAP = ("zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,"
           "zscale=t=bt709:m=bt709:r=tv,format=yuv420p")


def _transfer(path):
    p = subprocess.run([find_tool("ffprobe"), "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=color_transfer", "-of", "default=nw=1:nk=1", path],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.stdout.decode("utf-8", "replace").strip()


def _has_filter(name):
    p = subprocess.run([find_tool("ffmpeg"), "-hide_banner", "-filters"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return (" %s " % name) in p.stdout.decode("utf-8", "replace")


def render_plan(p, out, fade_in=0.03, fade_out=0.04, lufs=None, clean=None, video=True):
    lufs = float(p.get("lufs", -16) if lufs is None else lufs)
    clean = bool(p.get("clean", False) if clean is None else clean)
    hdr = {}
    if video:
        for src in {pc[0] for pc in p["pieces"]}:
            trc = _transfer(p["sources"][src]["file"])
            hdr[src] = trc in HDR_TRC
        if any(hdr.values()) and not _has_filter("zscale"):
            sys.exit("ERROR: HLG/PQ source (%s) needs a tone map to BT.709 and this ffmpeg has no zscale; "
                     "convert it first (references/colour.md) or use --audio-only" %
                     ", ".join(k for k, v in hdr.items() if v))
    # one input per piece, seeked before -i: decoding stays short whatever the piece order
    inp, vf, af, vcat, acat = [], [], [], "", ""
    for i, (src, a, b) in enumerate(p["pieces"]):
        d = b - a
        if d <= fade_in + fade_out:
            sys.exit("ERROR: piece %d is shorter than its fades (%.3f s)" % (i, d))
        inp += ["-ss", "%.3f" % a, "-t", "%.3f" % d, "-i", p["sources"][src]["file"]]
        tm = (TONEMAP + ",") if hdr.get(src) else ""
        vf.append("[%d:v]%ssetparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709,setpts=PTS-STARTPTS[v%d]"
                  % (i, tm, i))
        af.append("[%d:a]asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=mono,"
                  "apad=whole_dur=%.3f,atrim=0:%.3f,"
                  "afade=t=in:d=%.3f,afade=t=out:st=%.3f:d=%.3f[a%d]" % (i, d, d, fade_in, d - fade_out, fade_out, i))
        vcat += "[v%d][a%d]" % (i, i)
        acat += "[a%d]" % i
    n = len(p["pieces"])
    fc_audio = af + ["%sconcat=n=%d:v=0:a=1[ac]" % (acat, n)]
    fc = (vf + af + ["%sconcat=n=%d:v=1:a=1[vc][ac]" % (vcat, n)]) if video else fc_audio
    chain = (CLEAN + ",") if clean else ""
    ff = find_tool("ffmpeg")
    # pass 1: measure
    meas = subprocess.run([ff, "-hide_banner", "-nostats"] + inp + [
        "-filter_complex", ";".join(fc_audio) + ";[ac]%span=stereo|c0=c0|c1=c0,loudnorm=I=%.1f:TP=-1.5:LRA=11:print_format=json[m]" % (chain, lufs),
        "-map", "[m]", "-f", "null", "-"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    txt = meas.stderr.decode("utf-8", "replace")
    jm = re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", txt)
    if meas.returncode != 0 or not jm:
        sys.exit("ERROR: loudness pass failed: " + txt[-600:])
    m = json.loads(jm[-1])
    ln = ("loudnorm=I=%.1f:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:"
          "offset=%s:linear=true" % (lufs, m["input_i"], m["input_tp"], m["input_lra"], m["input_thresh"],
                                     m["target_offset"]))
    fc2 = fc + ["[ac]%span=stereo|c0=c0|c1=c0,%s,aresample=48000[ao]" % (chain, ln)]
    cmd = [ff, "-v", "error", "-y"] + inp + ["-filter_complex", ";".join(fc2)]
    if video:
        cmd += ["-map", "[vc]", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
                "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709"]
    cmd += ["-map", "[ao]", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out]
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if r.returncode != 0:
        sys.exit("ERROR: render failed: " + r.stderr.decode("utf-8", "replace")[-800:])
    return out


# ---------------------------------------------------------------- CLI
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("align", help="offset between two recordings")
    s.add_argument("a")
    s.add_argument("b")
    s.add_argument("--max", type=float, default=120.0, help="largest offset searched (s), default 120")
    s = sub.add_parser("silence", help="silences shared by all tracks")
    s.add_argument("tracks", nargs="+", help="FILE or FILE@OFFSET (offset vs the first track)")
    s.add_argument("--below", type=float, default=24.0, help="dB under each track's loud level, default 24")
    s.add_argument("--min", type=float, default=0.08, help="shortest silence kept (s), default 0.08")
    s.add_argument("--from", dest="a", type=float, default=0.0)
    s.add_argument("--to", dest="b", type=float, default=None)
    s = sub.add_parser("who", help="speaker or other voice, every 0.25 s")
    s.add_argument("near")
    s.add_argument("far")
    s.add_argument("--offset", type=float, default=0.0, help="far time = near time + offset")
    s.add_argument("--from", dest="a", type=float, default=0.0)
    s.add_argument("--to", dest="b", type=float, default=None)
    s.add_argument("--threshold", type=float, default=None, help="score split (default: measured two-cluster midpoint)")
    s = sub.add_parser("check", help="flag other voices inside or near every piece of a plan")
    s.add_argument("plan")
    s.add_argument("--edge", type=float, default=0.3)
    s.add_argument("--threshold", type=float, default=None)
    s = sub.add_parser("snap", help="move piece edges into shared silences")
    s.add_argument("plan")
    s.add_argument("--out", required=True)
    s.add_argument("--reach", type=float, default=0.6)
    s = sub.add_parser("coverage", help="transcript vs script")
    s.add_argument("words", help="Whisper-style JSON (segments[].words[] or segments[].text)")
    s.add_argument("script", help="text file with the script")
    s.add_argument("--lang", default=None, help="'tr' or 'az' for Turkic casing (I/ı, İ/i); default: guessed from the script")
    s = sub.add_parser("render", help="cut and join the pieces")
    s.add_argument("plan")
    s.add_argument("--out", required=True)
    s.add_argument("--lufs", type=float, default=None, help="loudness target, default plan 'lufs' or -16")
    s.add_argument("--clean", action="store_true", help="dialogue clean-up (high-pass, denoise, EQ, compressor)")
    s.add_argument("--audio-only", action="store_true")
    a = ap.parse_args()

    if a.cmd == "align":
        off, sc = align(a.a, a.b, a.max)
        print("offset %+.3f s  (time in B = time in A %+.3f)  match %.2f%s" %
              (off, off, sc, "  LOW: check by ear" if sc < 0.3 else ""))
    elif a.cmd == "silence":
        tr = [parse_track(t) for t in a.tracks]
        for g0, g1 in shared_silence(tr, a.below, a.min):
            if g1 >= a.a and (a.b is None or g0 <= a.b):
                print("%.2f-%.2f  (%.2f s)" % (g0, g1, g1 - g0))
    elif a.cmd == "who":
        rows, c, thr = who(a.near, a.far, a.offset, a.a, a.b, a.threshold)
        print("clusters %.2f / %.2f, split at %.2f%s" % (c[0], c[1], thr,
              "  (voices do not separate: check by ear)" if c[1] - c[0] < 1 else ""))
        for t, lab, d in rows:
            if lab != "quiet":
                print("%7.2f  %-7s score %+5.2f" % (t, lab, d))
    elif a.cmd == "check":
        rows = check_plan(load_plan(a.plan), a.edge, a.threshold)
        for i, src, x, y, st, note in rows:
            print("%-9s piece %2d %s %.2f-%.2f  %s" % (st, i, src, x, y, note))
        nf = sum(1 for r in rows if r[4] == "FAIL")
        nu = sum(1 for r in rows if r[4] == "UNCHECKED")
        print("%d pieces, %d FAIL, %d unchecked" % (len(rows), nf, nu))
        sys.exit(1 if nf else 0)
    elif a.cmd == "snap":
        newp, notes = snap_plan(load_plan(a.plan), a.reach)
        with open(a.plan, encoding="utf-8") as f:
            raw = json.load(f)
        raw["pieces"] = newp["pieces"]
        if os.path.dirname(os.path.abspath(a.out)) != os.path.dirname(os.path.abspath(a.plan)):
            raw["sources"] = newp["sources"]  # different folder: keep absolute paths so they still resolve
        with open(a.out, "w", encoding="utf-8") as f:
            json.dump(raw, f, ensure_ascii=False, indent=1)
        for n in notes:
            print("WARN", n)
        print("written", a.out)
    elif a.cmd == "coverage":
        with open(a.script, encoding="utf-8") as f:
            stext = f.read()
        lang = a.lang or guess_lang(stext)
        heard = load_words(a.words, lang)
        script = words_of(stext, lang)
        miss, extra, rep, dist = coverage(heard, script)
        print("script %d words, heard %d, distance %d" % (len(script), len(heard), dist))
        print("missing:", " ".join(miss) or "none")
        print("extra:", " ".join("%s@%s" % (w, "?" if t is None else "%.2f" % t) for w, t in extra) or "none")
        print("repeats:", " ".join("%s@%s" % (w, "?" if t is None else "%.2f" % t) for w, t in rep) or "none")
        sys.exit(1 if miss or rep else 0)
    elif a.cmd == "render":
        p = load_plan(a.plan)
        print(render_plan(p, a.out, lufs=a.lufs, clean=(True if a.clean else None), video=not a.audio_only))


if __name__ == "__main__":
    main()
