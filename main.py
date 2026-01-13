import GeneticsEngine
import ReproductionEngine




allele = GeneticsEngine.Allele()
maternal_export = GeneticsEngine.exporter
paternal_export = GeneticsEngine.exporter
repro = ReproductionEngine.Reproduction()
p = GeneticsEngine.Phenotype()
g = GeneticsEngine.Genome()
gene = GeneticsEngine.Gene()

allele.allele_runner()




gene
g.genome_builder()
g.disorderer()
p.sexer()
p.heighting()
p.eyes()
p.hair()
p.print()


repro.trigger()