import os
import sys


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(inp)[0]
    with open(os.path.join(inp, name), "rb") as f:
        data = f.read()
    raw = list(map(int, data.split()))
    n = raw[0]
    if n == 1:
        ans = 0
    else:
        # (w, u, v) tuples sort by weight first with no key function
        edges = sorted(zip(raw[4::3], raw[2::3], raw[3::3]))
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            # find with path halving
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    os.makedirs(out, exist_ok=True)
    stem = name.rsplit(".", 1)[0]
    path = os.path.join(out, stem + ".out")
    with open(path, "w") as f:
        f.write(str(ans) + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
