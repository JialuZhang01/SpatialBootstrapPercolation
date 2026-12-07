
import numpy as np
import matplotlib.pyplot as plt

plt.figure(figsize=(5.6, 4.8))

c_draw = ['#7F318D', '#1072BD', '#EDB021', '#D7592C']
markers = ['s', 'o', '*', '^']


bin_width = 1.0
r_min = 1.0
r_max = 500.0
fit_min = 1.0
fit_max = 500.0


bin_edges = np.arange(r_min, r_max + bin_width, bin_width)
bin_centers = 0.5 * (bin_edges[:-1] + bin_edges[1:])
widths = np.diff(bin_edges)

zetas = [3, 6, 12, 1000]

for idx, z in enumerate(zetas):

    l_list, c_list = [], []

    
    with open(f'zeta{z}_l_num.txt', 'r', encoding='utf-8-sig') as f0:
        for line in f0:
            parts = line.strip().split('\t')
            if not parts or not parts[0]:
                continue

            for item in parts[1:]:
                item = item.strip()
                if item and ',' in item:
                    ls, cs = item.split(',', 1)
                    l_list.append(float(ls))
                    c_list.append(float(cs))

    l_arr = np.array(l_list, dtype=float)
    c_arr = np.array(c_list, dtype=float)

    
    if len(l_arr) == 0 or len(c_arr) == 0:
        print(f"Warning: no valid data for zeta={z}")
        continue

    if not np.all(np.isfinite(l_arr)) or not np.all(np.isfinite(c_arr)):
        print(f"Warning: non-finite data for zeta={z}")
        continue

    if np.any(c_arr < 0):
        print(f"Warning: negative counts found for zeta={z}")
        continue

    
    total_accepted_edges = c_arr.sum()

    if total_accepted_edges <= 0:
        print(f"Warning: invalid total edge count for zeta={z}")
        continue

    
    bin_counts, _ = np.histogram(
        l_arr,
        bins=bin_edges,
        weights=c_arr
    )

   
    if not np.isclose(bin_counts.sum(), total_accepted_edges):
        print(
            f"Warning: zeta={z}, some edges fall outside "
            f"the binning range [{r_min}, {r_max}]."
        )

    prob_mass = bin_counts / total_accepted_edges
    prob_density = prob_mass / widths

    all_mask = (
        (prob_density > 0) &
        np.isfinite(prob_density)
    )

    plt.scatter(
        bin_centers[all_mask],
        prob_density[all_mask],
        marker=markers[idx],
        s=42,
        facecolors='none',
        edgecolors=c_draw[idx],
        alpha=0.65
    )

    
    fit_mask = (
        (bin_edges[:-1] >= fit_min - 1e-9) &
        (bin_edges[1:] <= fit_max + 1e-9) &
        (prob_density > 0) &
        np.isfinite(prob_density)
    )

    x_fit = bin_centers[fit_mask]
    y_fit = prob_density[fit_mask]

    
    if len(x_fit) < 2:
        print(f"Warning: insufficient fitting points for zeta={z}")
        continue

   
    slope, intercept = np.polyfit(x_fit, np.log(y_fit), 1)

    
    print(
        f"zeta={z}, "
        f"bin_width={bin_width}, "
        f"fit_range=[{fit_min}, {fit_max}], "
        f"number_of_bins={len(x_fit)}, "
        f"slope={slope:.8f}"
    )

    
    x_line = np.linspace(fit_min, fit_max, 200)

    plt.plot(
        x_line,
        np.exp(intercept + slope * x_line),
        '--',
        color=c_draw[idx],
        linewidth=1.5,
        label=fr'$\zeta={z}$, slope$={slope:.4g}$'
    )


plt.yscale('log')
plt.minorticks_on()
plt.xlabel(r'Link length, $l$', fontsize=18)
plt.ylabel(r'$p(l)$', fontsize=18)
plt.tick_params(labelsize=16)

plt.legend(
    loc="lower right",
    bbox_to_anchor=(1.03, 0.22),
    frameon=False,
    fontsize=11.5
)

plt.ylim(bottom=2e-8, top=1)

plt.savefig('Pl_slope.pdf')
plt.show()