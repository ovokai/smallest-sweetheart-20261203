import json, os, re, sys

M = {'happy': 'yay', 'sad': 'sorry', 'tired': 'rest', 'anxious': 'breathe',
     'angry': 'vent', 'excited': 'woohoo', 'lonely': 'beside', 'bored': 'game'}

def words(s):
    return re.findall(r'[^\W_]+', s)

def names(s):
    return [w for w in words(s) if w != 'I' and w[0].isupper()]

def load():
    try:
        fs = sorted(f for f in os.listdir('/input') if f.endswith('.in'))
    except OSError:
        fs = []
    if fs:
        with open('/input/' + fs[0], encoding='utf-8') as f:
            return json.load(f), '/output/' + fs[0][:-3] + '.out'
    return json.loads(sys.stdin.read()), None

def main():
    c, outp = load()
    n, mood, hist, msg = c['name'], c['mood'], c['history'], c['message']
    user = [h[6:] for h in hist if h.startswith('user: ')]
    mw = {w.lower() for w in words(msg) if len(w) >= 3}
    rec = []
    for line in user:
        if any(len(w) >= 3 and w.lower() in mw for w in words(line)):
            for nm in names(line):
                if nm not in rec:
                    rec.append(nm)
    ws = words(msg)
    echo = next((w for w in ws if len(w) >= 3), ws[0] if ws else 'hey')
    if rec:
        reply = f"{n}, {M[mood]}! {echo}, I remember {' and '.join(rec)}."
    else:
        reply = f"{n}, {M[mood]}! {echo}, I'm here for you."
    rem = []
    for nm in names(msg):
        if nm not in rem:
            rem.append(nm)
    text = json.dumps({'reply': reply, 'remember': rem}, ensure_ascii=False) + '\n'
    if outp:
        os.makedirs('/output', exist_ok=True)
        with open(outp, 'w', encoding='utf-8') as f:
            f.write(text)
    else:
        sys.stdout.write(text)

main()
