import numpy as np, math
W, H, FOV = 1080, 1920, 40.0
def cam_at(c0, c1, u): return [a + (b - a) * u for a, b in zip(c0, c1)]
def project(c, p):
    pos = np.array(c[:3]); look = np.array(c[3:6]); f = look - pos; f /= np.linalg.norm(f)
    r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f)
    d = np.array(p) - pos; z = d @ f; x = d @ r; y = d @ u
    t = math.tan(math.radians(FOV / 2)); asp = W / H
    sx = (x / (z * t * asp)) * .5 + .5; sy = .5 - (y / (z * t)) * .5
    return sx * W, sy * H, z
def stand(c, x, z, h, units=340.0):
    """screen feet position and rig scale for a character standing at world (x, 0, z) with height h."""
    fx, fy, d = project(c, (x, 0, z)); hx, hy, _ = project(c, (x, h, z))
    return fx, fy, (fy - hy) / units
