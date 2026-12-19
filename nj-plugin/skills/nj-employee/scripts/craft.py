"""Drives an open ArtCraft-suite app (VectorCraft, EffectCraft, LoopCraft ...) through its control channel. Runs on the remote PC.

Start the app in a -Screen -AsUser job with `--control <port>`, then from any job:
    from craft import App
    e = App(9877)
    e('comp.new', name='Intro')            # an engine command
    e.raw('render.frame', time=1, path=p)  # any other method
The token comes from `token_file`, else CRAFT_TOKEN_FILE, else the newest control/<port>.token the app wrote. LoopCraft wrote
none and needed none. VectorCraft wrote none but needs one: set VECTORCRAFT_CONTROL_TOKEN (64 hex) before starting it and
put the same value in a file for this client.
    python craft.py --selftest
"""
import glob, json, os, socket


class CraftError(RuntimeError):
    pass


class App:
    def __init__(self, port, token_file=None):
        pats = [r'%LOCALAPPDATA%\ArtCraft\**\control', r'%APPDATA%\*Craft\control']
        found = [f for p in pats for f in glob.glob(os.path.join(os.path.expandvars(p), f'{port}.token'), recursive=True)]
        token_file = token_file or os.environ.get('CRAFT_TOKEN_FILE') or max(found, key=os.path.getmtime, default=None)
        self.sock = socket.create_connection(('127.0.0.1', port), 10)
        self.sock.settimeout(900)  # a render can hold one reply for minutes
        self.f = self.sock.makefile('rwb')
        if token_file:
            with open(token_file) as t:
                self.raw('auth', token=t.read().strip())

    def raw(self, method, /, **params):
        self.f.write((json.dumps({'id': 1, 'method': method, 'params': params}) + '\n').encode())
        self.f.flush()
        line = self.f.readline()
        if not line:
            raise CraftError(f'{method}: the app closed the connection')
        reply = json.loads(line)
        if not reply.get('ok'):
            shown = '(hidden)' if method == 'auth' else json.dumps(params)[:300]
            raise CraftError(f'{method} {shown}: {reply.get("error")}')
        return reply.get('result')

    def __call__(self, command, /, **params):
        return self.raw('engine.execute', command=command, params=params)


def _selftest():
    import tempfile, threading
    srv = socket.create_server(('127.0.0.1', 0))
    port = srv.getsockname()[1]

    def serve():
        f = srv.accept()[0].makefile('rwb')
        for line in f:
            q = json.loads(line)
            p = q['params']
            ok = p.get('token') == 'good' if q['method'] == 'auth' else p.get('command') != 'bad'
            f.write((json.dumps({'ok': ok, 'result': p, 'error': None if ok else 'refused'}) + '\n').encode())
            f.flush()
    threading.Thread(target=serve, daemon=True).start()
    with tempfile.TemporaryDirectory() as d:
        t = os.path.join(d, 't')
        with open(t, 'w') as f:
            f.write('good\n')
        a = App(port, t)
    # a command may itself take a parameter called "command" or "method"
    assert a('describe', command='x', method='y') == {'command': 'describe', 'params': {'command': 'x', 'method': 'y'}}
    try:
        a('bad')
    except CraftError as e:
        assert 'refused' in str(e)
    else:
        raise AssertionError('a refused command must raise')
    print('craft.py selftest: PASS')


if __name__ == '__main__':
    import sys
    if sys.argv[1:] == ['--selftest']:
        _selftest()
    else:
        sys.exit(__doc__)
