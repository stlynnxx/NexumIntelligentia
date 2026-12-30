import GeneticsEngine
import ReproductionEngine

# this is for generating a genetic profile free of the reproductive process
class StaticGenerator:
    def __init__(self, x):
        genetic_profile = {}
        genetic_profile[f"profile_{x}"] = GeneticsEngine.AlleleInterface()
        return genetic_profile
