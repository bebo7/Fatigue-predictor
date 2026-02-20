
class Material:
  def __init__(
    self,
    name,
    yield_strength,
    ultimate_tensile_strength,
    endurance_limit = None,
    fracture_strength = None,
    K_IC = None,
    fatigue_strength_coefficient = None,
    fatigue_strength_exponent = None,
    fatigue_ductility_coefficient = None
  ):
    self.name = name
    self.yield_strength = yield_strength
    self.ultimate_tensile_strength = ultimate_tensile_strength
    if (endurance_limit == None):
      self.endurance_limit = ultimate_tensile_strength/2 # Røft estimat

    self.fracture_strength = fracture_strength
    self.K_IC = K_IC
    self.fatigue_strength_coefficient = fatigue_strength_coefficient
    self.fatigue_strength_exponent = fatigue_strength_exponent
    self.fatigue_ductility_coefficient = fatigue_ductility_coefficient