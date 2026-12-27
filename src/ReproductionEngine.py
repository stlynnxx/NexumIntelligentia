from asyncio.windows_events import NULL

import GeneticsEngine
from StaticGenerator import *


# This is where we will build out our inheritance engine. This will need to take a set of genes from each parent,
# and run them through punnet square logic. Imprinted genes will also need to be accounted for.
class Genomer:
    def __init__(self, origin_flag):
        self.genomes = {
            "Maternal": {},
            "Paternal": {}
        }
        export_gene = {}
        if origin_flag != int:
            print("Origin flag error")
            exit(1)
        self.genomer_init(origin_flag)
        # self.reproduction = Reproduction
        # the paternal genomes need to imported internally and handed off
        self.maternal_genome = maternal_genome
        self.paternal_genome = paternal_genome
        export_gene["export"] = self.punnet(maternal_gene, maternal_genome, paternal_gene, paternal_genome)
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
    def genome_import(self):
        # Still coming up with ideas for this
        # I think that we will import/export genetic profiles in nex, so we'll likely
        # need some compiler calls here regarding parsing that information, and as of writing this comment,
        # I don't have that set up at the moment.
        # Let's say that imported_genome represents a genome constructed from an imported nex file, and is a dict
        # with the contents of the imported nex file
        imported_genome = {
            "Sex": [],
            "SRY": []
        }
        try:
            if imported_genome["Sex"] == "Paternal":
                self.genomes["Paternal"] = imported_genome
            elif imported_genome["Sex"] == "Maternal":
                self.genomes["Maternal"] = imported_genome
        except KeyError:
            raise KeyError("Genome error")


    def genomer_init(self, origin_flag):
        if origin_flag == 0:
            self.genome_import()
            # We will now need to loop through the genes in each profile export and run them through the
            # punnet logic
        elif origin_flag == 1:
            # static generation
            StaticGenerator()
        else:
            print("genomer init error")
            exit(1)

    def export(self, export_val):
        return export_val


class Reproduction:
    def __init__(self, maternal_genome, paternal_genome):
        self.allele_interface = GeneticsEngine.AlleleInterface()
        self.maternal_genome = maternal_genome
        self.paternal_genome = paternal_genome
        Genomer.export()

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











