import os, sys

def solve(data):
    toks = data.split()
    t = int(toks[0])
    pos = 1
    out = []
    for _ in range(t):
        R = int(toks[pos]); C = int(toks[pos + 1]); pos += 2
        rows = toks[pos:pos + R]; pos += R
        W = C + 2
        grid = b'#' * W + b''.join(b'#' + r + b'#' for r in rows) + b'#' * W
        s = grid.find(b'S')
        e = grid.find(b'E')
        n = len(grid)
        dist = [-1] * n
        dist[s] = 0
        q = [s]
        head = 0
        ans = -1
        while head < len(q):
            u = q[head]; head += 1
            d = dist[u] + 1
            v = u - 1
            if dist[v] < 0 and grid[v] != 35:
                if v == e: ans = d; break
                dist[v] = d; q.append(v)
            v = u + 1
            if dist[v] < 0 and grid[v] != 35:
                if v == e: ans = d; break
                dist[v] = d; q.append(v)
            v = u - W
            if dist[v] < 0 and grid[v] != 35:
                if v == e: ans = d; break
                dist[v] = d; q.append(v)
            v = u + W
            if dist[v] < 0 and grid[v] != 35:
                if v == e: ans = d; break
                dist[v] = d; q.append(v)
        out.append(str(ans))
    return ('\n'.join(out) + '\n').encode()

def main():
    try:
        names = os.listdir('/input')
    except OSError:
        names = []
    if names:
        name = names[0]
        with open('/input/' + name, 'rb') as f:
            data = f.read()
        res = solve(data)
        os.makedirs('/output', exist_ok=True)
        stem = name[:-3] if name.endswith('.in') else name
        with open('/output/' + stem + '.out', 'wb') as f:
            f.write(res)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))

main()
