
from backend.fatigue import mean_stress_correction
from material_db import *

import numpy as np

# max_stress = [900, 450]
# min_stress = [450, -900]

# mean_stress_correction(nablo_4310, max_stress, min_stress)
# mean_stress_correction(nablo_4310, max_stress, min_stress, show=True, auto_save_to='test')
# mean_stress_correction(SS_302, max_stress, min_stress)




mean_stress_correction(aluminium, 118.1, 0)