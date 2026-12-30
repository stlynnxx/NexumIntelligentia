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
        export = {
            "export_genome": {}
        }
        if origin_flag != int:
            raise ValueError("Origin flag error, genomer")

        export["export_genome"] = self.genomer_init(origin_flag)
        return export


    def genomer_init(self, origin_flag):
        try:
            match origin_flag:
                case 0:
                    # This will handle parental generation, the pass is temporary
                    pass

                case 1:
                    # static generation
                    for x in range(0, 2):
                        self.StaticGenerator = StaticGenerator()
                        if x == 0:
                            self.genomes["Maternal"] = StaticGenerator(x)
                        elif x == 1:
                            self.genomes["Paternal"] = StaticGenerator(x)
                        else:
                            print("Static generation error")
                            exit(1)

                    # punnet logic
                    export["export_genome"] = Reproduction.punnet(self.genomes["Maternal"],self.genomes["Paternal"])
                    return export
                case 2:
                    # This will handle imported genomes; pass is temporary
                    pass
                case _:
                    raise ValueError("Invalid origin flag")
        except KeyError:
            raise KeyError("Genomer_init match error")
        if (self.genomes["Maternal"] or self.genomes["Paternal"] == NULL):
            raise KeyError("Genome dict null")


    def export(self):
        return self.genomes


class Reproduction:
    def __init__(self, maternal_genome, paternal_genome):
        self.pheno_export = GeneticsEngine.AlleleInterface()
        # self.agent_sex = self.static_sexer()
        self.maternal_genome = maternal_genome
        self.paternal_genome = paternal_genome
        self.genomes = Genomer.export()

    def static_sexer(self):
        if self.pheno_export == NULL:
            raise ValueError("Pheno export from static sexer error")
        else:
            try:
                sex = self.pheno_export["Sex"]
                return sex
            except KeyError:
                raise ValueError("Static Sexer error")



    def punnet(self):
        # This logic should aim to list all possible allelic combinations based on parental genomal input.
        # Cases:
        #  Maternal | Paternal

        # A        -    A       =   AA
        # A        -    a       =   Aa
        # a        -    A       =   Aa
        # a        -    a       =   aa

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

        try:
            if export_genome["Genes"] == NULL:
                raise ValueError("Null export genome error")
            return export_genome
        except KeyError:
            raise KeyError("export_genome error")











