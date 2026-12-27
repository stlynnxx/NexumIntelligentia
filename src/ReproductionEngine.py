from asyncio.windows_events import NULL

import GeneticsEngine
from StaticGenerator import *


# This is where we will build out our inheritance engine. This will need to take a set of genes from each parent,
# and run them through punnet square logic. Imprinted genes will also need to be accounted for.
class Genomer:
    def __init__(self, origin_flag):
        self.genomes = {
            "Maternal": {
                "Sex": {},
                "Genes": {}
            },
            "Paternal": {
                "Sex": {},
                "Genes": {}
            }
        }
        export_gene = {}
        if origin_flag != int:
            raise ValueError("Origin flag error")

        # the init needs to be called twice
        self.genomer_init(origin_flag)
        # At this point the genomes should be loaded into the dict and available for the punnet logic
        #
        Reproduction.punnet(self.genomes["Maternal"], self.genomes["Paternal"])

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
    def genome_import(self, origin_flag):
        imported_genome = {
            "Sex": [],
            "Genes": {
                "SRY": []
            }
        }
        import_dict = {}
        if origin_flag == 0:
            # parental generation
        elif origin_flag == 1:
            # Static Generation
            import_dict = GeneticsEngine.AlleleInterface()
            # right now imported_genome is the end point of a process yet to be built
            imported_genome["Sex"] = import_dict["Sex"]
            for gene in imported_genome["Genes"]:
                imported_genome["Genes"][gene] = gene
            try:
                if imported_genome["Sex"] == "Maternal":
                    self.genomes["Maternal"]["Sex"] = imported_genome["Sex"]
                    self.genomes["Maternal"]["Genes"] = imported_genome["Genes"]

                elif imported_genome["Sex"] == "Paternal":
                    self.genomes["Paternal"]["Sex"] = imported_genome["Sex"]
                    self.genomes["Paternal"]["Genes"] = imported_genome["Genes"]
            except KeyError:
                raise KeyError("Genome error")

    def genome_import(self):
        imported = GeneticsEngine.AlleleInterface.export()
        return imported

    def genomer_init(self, origin_flag):
        try:
            if origin_flag == 0:
                self.genome_import()
                # We will now need to loop through the genes in each profile export and run them through the
                # punnet logic
            elif origin_flag == 1:
                # static generation
                for x in range(0,2):
                    if x == 0:
                        self.genomes["Maternal"] = StaticGenerator(x)
                    elif x == 1:
                        self.genomes["Paternal"] = StaticGenerator(x)
                    else:
                        print("Static generation error")
                        exit(1)
            else:
                print("genomer init error")
                exit(1)
        except KeyError:
            raise KeyError("Genome error")
        if (self.genomes["Maternal"] or self.genomes["Paternal"] == NULL):
            raise KeyError("Genome dict null")


    def export(self):
        return self.genomes


class Reproduction:
    def __init__(self, maternal_genome, paternal_genome):
        self.allele_interface = GeneticsEngine.AlleleInterface()
        self.maternal_genome = maternal_genome
        self.paternal_genome = paternal_genome
        self.genomes = Genomer.export()


    def punnet(self):
        export_genome = {
            "Genes": {},
        }

        for m_gene, p_gene in self.genomes["Maternal"]["Genes"], self.genomes["Paternal"]["Genes"]:
            if m_gene or p_gene == NULL:
                raise ValueError("Empty Punnet Genome error")
            if m_gene != p_gene:
                raise ValueError("Genome mismatch error")
            match m_gene, p_gene:
                case ("A", "A"):
                    export_genome["Genes"][f"{m_gene}"] = "AA"
                case ("A", "a"):
                    export_genome["Genes"][f"{m_gene}"] = "Aa"
                case ("a", "A"):
                    export_genome["Genes"][f"{m_gene}"] = "aA"
                case ("a", "a"):
                    export_genome["Genes"][f"{m_gene}"] = "aa"
                case _:
                    raise ValueError("Punnet error")

        export_gene[gene] = export_genome
            # this may not be the correct value to return
            return export_gene[gene]











