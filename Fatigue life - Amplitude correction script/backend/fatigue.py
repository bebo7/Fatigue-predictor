
import numpy as np
import matplotlib.pyplot as plt

from datetime import date
import os

def plot_yield_line(Material, mean_stress):
  return -np.abs(mean_stress) + Material.yield_strength

def goodman_correction(Material, mean_stress, amplitude_stress):
  return amplitude_stress * (1 - (mean_stress/Material.ultimate_tensile_strength))

def gerber_correction(Material, mean_stress, amplitude_stress):
  return amplitude_stress * (1 - (mean_stress/Material.ultimate_tensile_strength)**2)

def sodeberg_correction(Material, mean_stress, amplitude_stress):
  return amplitude_stress * (1 - (mean_stress/Material.yield_strength))

def morrow_correction(Material, mean_stress, amplitude_stress):
  return amplitude_stress * (1 - (mean_stress/Material.fatigue_strength_coefficient))

def ASME_correction(Material, mean_stress, amplitude_stress):
  return amplitude_stress * (1 - (mean_stress/Material.yield_strength)**2)

def SWT_correction(Material, mean_stress, amplitude_stress):
  return (np.sqrt(4*amplitude_stress**2 + mean_stress**2) - mean_stress)/2



def mean_stress_correction(
  Material,
  max_stress,
  min_stress,
  model="goodman, gerber, sodeberg",
  sample_label='Stress instance',
  compression=False,
  sensitivity_factors=np.array([1.0]),
  yield_line=True,
  x_axis=True,
  y_axis=True,
  auto_save_to=False,
  show=True,
  format='png'
):
  mean_stress = np.array(np.array(max_stress) + np.array(min_stress))/2
  amplitude_stress = np.abs((np.array(max_stress) - np.array(min_stress))/2)
  
  corrected_endurance_limit = Material.endurance_limit
  for n in sensitivity_factors: corrected_endurance_limit = corrected_endurance_limit * n

  if (mean_stress < 0).any() or compression:
    x_y = np.linspace(-Material.yield_strength, Material.yield_strength, 10**6)
    x_u = np.linspace(-Material.ultimate_tensile_strength, Material.ultimate_tensile_strength, 10**6)
  else:
    x_y = np.linspace(0, Material.yield_strength, 10**6)
    x_u = np.linspace(0, Material.ultimate_tensile_strength, 10**6)
  
  if x_axis:
    plt.axhline(y=0, color='black', linewidth=0.8)
  if y_axis:
    plt.axvline(x=0, color='black', linewidth=0.8)

  if yield_line:
    plt.plot(x_y, plot_yield_line(Material, x_y), linestyle='dashed', linewidth=1, color='black', alpha=0.5, label='Yield line')

  if "goodman" in model.lower():
    plt.plot(x_u, goodman_correction(Material, x_u, corrected_endurance_limit), label='Goodman', color='tab:blue')
  if "gerber" in model.lower():
    plt.plot(x_u, gerber_correction(Material, x_u, corrected_endurance_limit), label='Gerber', color='tab:orange')
  if "sodeberg" in model.lower():
    plt.plot(x_y, sodeberg_correction(Material, x_y, corrected_endurance_limit), label='Sodeberg', color='tab:green')
  if "swt" in model.lower():
    plt.plot(x_u, SWT_correction(Material, x_u, corrected_endurance_limit), label='SWT', color='tab:purple')
  if "asme" in model.lower():
    plt.plot(x_y, ASME_correction(Material, x_y, corrected_endurance_limit), label='ASME', color='tab:brown')
  if "morrow" in model.lower():
    plt.plot(x_u, morrow_correction(Material, x_u, corrected_endurance_limit), label='Morrow', color='tab:olive')

  # plt.plot(x, goodman_correction(Material, x, amplitude_stress), label='Goodman')
  # plt.plot(x, gerber_correction(Material, x, amplitude_stress), label='Gerber')
  # plt.plot(x, sodeberg_correction(Material, x, amplitude_stress), label='Sodeberg')
  
  plt.scatter(mean_stress, amplitude_stress, marker='x', label=sample_label, color='black', zorder=100)

  plt.xticks(position=[0,-0.03])
  plt.yticks(position=[-0.03,0])

  plt.xticks([Material.yield_strength, Material.ultimate_tensile_strength], labels=["$\sigma_y$", "$\sigma_u$"], minor=True, position=[0,0.005])
  plt.yticks([Material.yield_strength, corrected_endurance_limit], labels=["$\sigma_y$", "$\sigma_e$"], minor=True, position=[0.005,0])

  plt.margins(0, tight = True)

  plt.title(f"Mean stress relations for {Material.name}")
  plt.xlabel("Mean stress $\sigma_m$ [MPa]", labelpad=1)
  plt.ylabel("Amplitude stress $\sigma_a$ [MPa]", labelpad=1)
  plt.legend()

  if auto_save_to != False:
    folder = "Saved figures"
    new_folder = auto_save_to
    file_name = f"{Material.name} - {model} - {date.today()}"
    file_path = os.path.join(folder, new_folder, file_name)

    # Create the folder if it doesn't exist
    if auto_save_to != '':
      new_folder_path = os.path.join(folder, new_folder)
      os.makedirs(new_folder_path, exist_ok=True)
    elif auto_save_to == True:
      os.makedirs(folder, exist_ok=True)
    else:
      os.makedirs(folder, exist_ok=True)

    # Save the figure
    plt.savefig(file_path)
    # plt.savefig(f"../Saved plots/{str(auto_save_to)}/{Material.name} - {model} - {date.today()}.png")
    # plt.savefig(file_name, format=format)
  if show:
    plt.show()
  else:
    plt.clf()
