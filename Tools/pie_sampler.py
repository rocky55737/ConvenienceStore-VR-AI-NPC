"""Wait for PIE start in the editor log, then sample BP_VRBodyComponent vars via MCP every ~0.25s until PIE ends.
usage: python pie_sampler.py <logfile> <outfile>
"""
import json, sys, time, re, urllib.request

LOG, OUT = sys.argv[1], sys.argv[2]
URL = 'http://127.0.0.1:8000/mcp'
PROPS = ["DbgCtrlTrackedL", "DbgCtrlTrackedR", "DbgHTValidL", "DbgHTValidR", "HTHandModeL", "HTHandModeR", "HTBlendL", "HTBlendR", "HTWristL", "HTWristR", "FingerOffsetsL", "FingerOffsetsR", "FingerRotsL", "FingerRotsR"]

def post(body, sid=None):
    h = {'Content-Type': 'application/json', 'Accept': 'application/json,text/event-stream'}
    if sid:
        h['Mcp-Session-Id'] = sid
    r = urllib.request.urlopen(urllib.request.Request(URL, json.dumps(body).encode(), h), timeout=10)
    return r.headers.get('Mcp-Session-Id'), r.read().decode('utf-8')

def read_log_from(pos):
    import os
    try:
        if os.path.getsize(LOG) < pos:
            pos = 0  # log rotated (editor restarted)
    except OSError:
        return '', pos
    with open(LOG, encoding='utf-8', errors='ignore') as f:
        f.seek(pos)
        data = f.read()
        return data, f.tell()

NOW = len(sys.argv) > 3 and sys.argv[3] == '--now'
with open(LOG, encoding='utf-8', errors='ignore') as f:
    if NOW:
        pos = 0
    else:
        f.seek(0, 2)
        pos = f.tell()

buf = ''
while 'Creating play world package' not in buf:
    time.sleep(1)
    d, pos = read_log_from(pos)
    buf += d
time.sleep(4)
d, pos = read_log_from(pos)
buf += d
pkg = re.findall(r'Creating play world package: (\S+)', buf)[-1]
mapname = pkg.split('/')[-1].split('_', 2)[-1]  # UEDPIE_0_L_Store -> L_Store
base = f"{pkg}.{mapname}:PersistentLevel.BP_VRCharacter_C_0"

sid, _ = post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "sampler", "version": "1"}}})
post({"jsonrpc": "2.0", "method": "notifications/initialized"}, sid)

def get(path, props, i):
    body = {"jsonrpc": "2.0", "id": i, "method": "tools/call", "params": {"name": "call_tool", "arguments": {
        "toolset_name": "editor_toolset.toolsets.object.ObjectTools", "tool_name": "get_properties",
        "arguments": {"instance": {"refPath": path}, "properties": props}}}}
    _, t = post(body, sid)
    if 'data:' in t[:50]:
        t = [l[5:] for l in t.splitlines() if l.startswith('data:')][-1]
    o = json.loads(t)
    txt = o.get('result', {}).get('content', [{}])[0].get('text', str(o))
    return txt

out = open(OUT, 'w', encoding='utf-8')
comp = None
for attempt in range(60):
    t = get(f"{base}.BP_VRBodyComponent", PROPS[:1], 2)
    if 'DbgCtrlTrackedL' in t:
        comp = f"{base}.BP_VRBodyComponent"
        break
    time.sleep(0.5)
out.write(f"# pkg {pkg} comp {comp}\n")
ctrl = {}
if comp:
    try:
        v = json.loads(json.loads(get(comp, ["Left Controller", "Right Controller"], 3))['returnValue'])
        for k, s_ in (("Left Controller", 'L'), ("Right Controller", 'R')):
            ref = (v.get(k) or {}).get('refPath')
            if ref:
                ctrl[s_] = ref
                out.write(f"# {k} = {ref} :: {get(ref, ['MotionSource', 'PlayerIndex', 'bDisplayDeviceModel'], 4)[:300]}\n")
    except Exception as e:
        out.write(f"# ctrl lookup failed {e}\n")
out.flush()
i = 10
while comp:
    d, pos = read_log_from(pos)
    if 'Shutting down PIE' in d or 'EndPlayMap' in d:
        out.write('# PIE ended\n')
        break
    i += 1
    try:
        t = get(comp, PROPS, i)
        v = json.loads(json.loads(t)['returnValue'])
        def b(k): return 'T' if v.get(k) else 'f'
        wl, wr = v.get('HTWristL', {}), v.get('HTWristR', {})
        cl = ''
        for s_, ref in ctrl.items():
            try:
                cv = json.loads(json.loads(get(ref, ['RelativeLocation'], i))['returnValue']).get('RelativeLocation', {})
                cl += f" c{s_}=({cv.get('x', cv.get('X', 0)):.1f},{cv.get('y', cv.get('Y', 0)):.1f},{cv.get('z', cv.get('Z', 0)):.1f})"
            except Exception:
                cl += f" c{s_}=?"
        line = (f"{time.strftime('%H:%M:%S')} ctrlTracked L={b('DbgCtrlTrackedL')} R={b('DbgCtrlTrackedR')}{cl} | L valid={b('DbgHTValidL')} mode={b('HTHandModeL')} blend={v.get('HTBlendL', 0):.2f} "
                f"wrist=({wl.get('X', wl.get('x', 0)):.1f},{wl.get('Y', wl.get('y', 0)):.1f},{wl.get('Z', wl.get('z', 0)):.1f}) | "
                f"R valid={b('DbgHTValidR')} mode={b('HTHandModeR')} blend={v.get('HTBlendR', 0):.2f} "
                f"wrist=({wr.get('X', wr.get('x', 0)):.1f},{wr.get('Y', wr.get('y', 0)):.1f},{wr.get('Z', wr.get('z', 0)):.1f})")
        def fr(k):
            a = v.get(k) or []
            if not a: return f"{k[6:]}=0"
            r = a[4] if len(a) > 4 else a[0]  # index_02
            return f"{k[6:]}={len(a)}(idx02 p{r.get('pitch',0):.0f} y{r.get('yaw',0):.0f} r{r.get('roll',0):.0f})"
        line += ' | ' + ' '.join(fr(k) for k in ("FingerOffsetsL", "FingerOffsetsR", "FingerRotsL", "FingerRotsR"))
        try:
            tv = json.loads(json.loads(get(base, ["TP_Valid", "TP_Visualizer", "TP_Trace", "TP_Path"], i))['returnValue'])
            vis = (tv.get('TP_Visualizer') or {}).get('refPath', '') if isinstance(tv.get('TP_Visualizer'), dict) else str(tv.get('TP_Visualizer'))
            trc = (tv.get('TP_Trace') or {}).get('refPath', '') if isinstance(tv.get('TP_Trace'), dict) else str(tv.get('TP_Trace'))
            line += f" | TP valid={tv.get('TP_Valid')} vis={vis.split('.')[-1] or '-'} trace={trc.split('.')[-1] or '-'} path={len(tv.get('TP_Path') or [])}"
            if vis and vis not in ('None', '-'):
                hv = json.loads(json.loads(get(vis, ["bHidden"], i))['returnValue'])
                line += f" visHidden={hv.get('bHidden')}"
        except Exception as e:
            line += f" | TP ? {str(e)[:80]}"
        if not globals().get('_dumped') and len(v.get('FingerOffsetsR') or []) >= 15:
            globals()['_dumped'] = True
            for k in ("FingerOffsetsL", "FingerOffsetsR", "FingerRotsL", "FingerRotsR"):
                out.write('# ' + k + ' ' + ' '.join(f"[{n}]p{r.get('pitch',0):.1f},y{r.get('yaw',0):.1f},r{r.get('roll',0):.1f}" for n, r in enumerate(v.get(k) or [])) + '\n')
    except Exception as e:
        line = f"{time.strftime('%H:%M:%S')} ERR {str(e)[:200]} {t[:200] if 't' in dir() else ''}"
    out.write(line + '\n')
    out.flush()
    time.sleep(0.25)
if not comp:
    out.write('# component not found\n')
out.close()
