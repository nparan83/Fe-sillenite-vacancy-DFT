f = '99_analiz/elf_tarama.py'
s = open(f).read()
R = [("""    k = np.unravel_index(np.argmax(np.where(ok & (r >= 1.5) & (r <= 2.5), sub, -1.0)), sub.shape)
    return sub[k], r[k], np.min(np.linalg.norm(dO - g[k], axis=1))""",
"""    w, b = ok & (r >= 1.5) & (r <= 2.5), (r >= 1.5) & (r <= 2.5)
    if not w.any():
        return np.nan, np.nan, np.nan, 0.0
    k = np.unravel_index(np.argmax(np.where(w, sub, -1.0)), sub.shape)
    return sub[k], r[k], np.min(np.linalg.norm(dO - g[k], axis=1)), w.sum() / b.sum()"""),
     ("    y = [sub[ok & (r >= x) & (r < x + dr)].max() for x in lo]",
      "    y = [q.max() if q.size else np.nan for q in (sub[ok & (r >= x) & (r < x + dr)] for x in lo)]"),
     ("    return y[k], x[k], y[k] - y[m].min()", "    return y[k], x[k], y[k] - np.nanmin(y[m])"),
     ("        return np.nan, np.nan, 0.0", "        return np.nan, np.nan, (0.0 if np.isfinite(y[(x >= 1.05) & (x <= 1.65)]).any() else np.nan)"),
     ("    sec = ['d1', 'd5', 'K2.3_E', 'K2.5_E', 'K2.6_E', 'K2.8_E', 'K3.4_E', 'K2.5_O', ",
      "    sec = ['d1', 'd5', 'K2.3_E', 'K2.5_E', 'K2.6_E', 'K2.8_E', 'K3.4_E', 'K2.5_O', 'K2.6_f', 'K3.4_f', ")]
for a, b in R:
    assert s.count(a) == 1, a[:40]
    s = s.replace(a, b)
assert s.count("for q in 'ErO']") == 2
s = s.replace("for q in 'ErO']", "for q in 'ErOf']")
open(f, 'w').write(s)
print('yama tamam')
