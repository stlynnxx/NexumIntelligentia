import GeneticsEngine
import ReproductionEngine

# this is for generating a genetic profile free of the reproductive process
class StaticGenerator:
    def __init__(self, x):
        genetic_profile = {}
        # we should repeat this twice and reset the GeneticsEngine between calls
        genetic_profile[f"exp_{x}"] = GeneticsEngine.AlleleInterface()
        # genetics engine still needs to be ensured to be resetting
        self.export(genetic_profile)
    def export(self, export_val):
        return export_val
