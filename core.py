"""datacloud-py-count-min-sketch — Sublinear-space heavy-hitter frequency estimator for high-volume event streams."""
import hashlib
class CountMin:
    def __init__(self, width=128, depth=4):
        self.w, self.d = width, depth
        self.t = [[0]*width for _ in range(depth)]
    def add(self, item, n=1):
        for r in range(self.d):
            c = int(hashlib.md5(f'{r}:{item}'.encode()).hexdigest(), 16) % self.w
            self.t[r][c] += n
    def query(self, item):
        return min(self.t[r][int(hashlib.md5(f'{r}:{item}'.encode()).hexdigest(), 16) % self.w] for r in range(self.d))
