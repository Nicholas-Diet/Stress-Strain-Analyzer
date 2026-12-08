from pathlib import Path
import numpy as np
from matplotlib import pyplot as plt
import math

MIN_STRESS = 50
MAX_STRESS = 250

path = Path('A500_t16_tensile.csv')
lines = path.read_text(encoding = 'utf-8').splitlines()

data = []
for line in lines[1:]:
    sigma_true, e_true = line.split(',')
    data.append((float(sigma_true) , float(e_true)))

def true_vals(sigma_true, e_true):
    strain = math.exp(e_true) - 1
    stress = sigma_true / (1 + strain)
    return stress, strain

def ultimate_tensile_strength(stresses):
    return max(stresses)

def offset_yield_strength(stresses, strains, modulus, offset):
    for stress , strain in zip(stresses, strains):
        line_stress = modulus * (strain - offset)
        if stress <= line_stress:
            return stress , strain        
    return None

def main():
    stresses = []
    strains = []
    for sigma_true , e_true in data:
        stress, strain = true_vals(sigma_true, e_true)
        stresses.append(stress)
        strains.append(strain)

    uts = ultimate_tensile_strength(stresses)

    fit_stress = []
    fit_strain = []
    for stress, strain in zip(stresses, strains):
        if MIN_STRESS < stress < MAX_STRESS:
            fit_stress.append(stress)
            fit_strain.append(strain)

    E, intercept = np.polyfit(fit_strain, fit_stress, 1)
    result = offset_yield_strength(stresses, strains, E, 0.002)

    print(f"Ultimate tensile strength = {uts:.1f}")
    print(f"Elastic Modulus = {E:.1f}")
    if result is None:
        print("No Result Found")
    else:
        print(f"Yield: {result[0]:.1f} MPa at strain {result[1]:.6f}")

    plt.style.use('dark_background')
    plt.plot(strains, stresses, color= 'cyan')
    uts_strain = strains[stresses.index(uts)]
    plt.scatter(uts_strain, uts, color ='red',
                zorder=3,s = 60, label = f'UTS = {uts:.1f}')
    if result is not None:
        plt.scatter(result[1], result[0],color='orange',
                    zorder=3,s=60, label = f'Yield Point = {result[0]:.1f}')
    plt.title("Stress Strain Curve")
    plt.xlabel("Strain")
    plt.ylabel("Stress (MPa)")
    plt.legend()
    plt.savefig("stress_strain_curve.png", dpi=200)
    plt.show()
main()
