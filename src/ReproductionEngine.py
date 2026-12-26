import GeneticsEngine


# This is where we will build out our inheritance engine. This will need to take a set of genes from each parent,
# and run them through punnet square logic. Imprinted genes will also need to be accounted for.

class Reproduction:
    def __init__(self, maternal_genome, paternal_genome):
        self.allele_interface = GeneticsEngine.AlleleInterface()
        self.maternal_genome = maternal_genome
        self.paternal_genome = paternal_genome



class BipotentialGonad:
    def __init__(self):
        export_gene = {}
        #self.reproduction = Reproduction
        # the paternal genomes need to imported internally and handed off
        self.maternal_genome = maternal_genome
        self.paternal_genome = paternal_genome
        export_gene["export"] = self.punnet(maternal_gene, maternal_genome,  paternal_gene, paternal_genome)
        self.export(export_gene["export"])


        # Here we will need to run punnet square logic with the two submitted genomes.
        # This logic should aim to list all possible allelic combinations based on parental genomal input.
        # Cases:
        #  Maternal | Paternal

         # A        -    A       =   AA
         # A        -    a       =   Aa
         # a        -    A       =   Aa
         # a        -    a       =   aa

       # We will need to be pulling


       # We will need to pull the genome of each individual gene from each genome and run them through
       # the punnet logic.
    def export(self, export_val):
        return export_val
    def punnet(self, maternal_gene, maternal_genome, paternal_gene, paternal_genome):
        maternal_gene = maternal_gene
        maternal_genome = maternal_genome
        paternal_gene = paternal_gene
        paternal_genome = paternal_genome
        export_gene = {}
        gene = maternal_gene
        export_genome = ""

        match maternal_genome, paternal_genome:
            case ("A", "A"):
                export_genome = "AA"
            case ("A", "a"):
                export_genome = "Aa"
            case ("a", "A"):
                export_genome = "aA"
            case ("a", "a"):
                export_genome = "aa"
            case _:
                print("Punnet Error, contact Stevie directly if you ever see this.")

        export_gene[gene] = export_genome
        # this may not be the correct value to return
        return export_gene[gene]









