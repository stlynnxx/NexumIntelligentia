import GeneticsEngine
import ReproductionEngine

# this is for generating a genetic profile free of the reproductive process
class StaticGenerator:
    def __init__(self):
        genetic_import = {}
        self.genetics = GeneticsEngine
        self.reproduction = ReproductionEngine
        # we should repeat this twice and reset the GeneticsEngine between calls
        for x in range(2):
            genetic_import[f"exp_{x}"] = GeneticsEngine.AlleleInterface()
            # genetics engine still needs to be ensured to be resetting
        self.export(genetic_import)
    def export(self, export_val):
        return export_val
