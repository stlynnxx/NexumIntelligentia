import random



geno_map = { "Gene 1": {"Idx": 0, "Geno": (0.25,0.50,0.75), "Variations": ("Normal", "Lowered"), "Multiplier": ()},
             "Gene 2": {"Idx": 1, "Geno": (0.25,0.50,0.75), "Variations": ("Normal", "Lowered"), "Multiplier": ()},
             "Gene 3": {"Idx": 2, "Geno": (0.25,0.50,0.75), "Variations": ("Normal", "Lowered"), "Mulitplier": ()},
             "Gene 4": {"Idx": 3, "Geno": (0.25,0.50,0.75), "Variations": ("Normal", "Lowered"), "Multiplier": ()},
             "Gene 5": {"Idx": 4, "Geno": (0.25,0.50,0.75), "Variations": ("Normal", "Lowered"), "Multiplier": ()},


}
export = {"Gene 1": {"Genotype": ()},
          "Gene 2": {"Genotype": ()},
          "Gene 3": {"Genotype": ()},
          "Gene 4": {"Genotype": ()},
          "Gene 5": {"Genotype": ()}
          }


class Allele:
    def __init__(self):
        self.gene = ""
        self.genotype = ""
        self.a, self.b, self.c = 0,0,0

        self.gene_count = 1
        self.multiplicant = 0
        for gene in geno_map:
            self.gene = gene
            print(f"Gene Loop: {self.gene}")
            self.genotyper()
            self.printer(self.a, self.b, self.c)
            self.save()
            self.multiplier()
            if self.gene_count <= 6:
                print(f"(Allele)Export: {export}")
            self.export()



    def genotyper(self):
        gene = self.gene
        self.a, self.b, self.c = geno_map.get(gene, {}).get("Geno", (0, 0, 0))
        print(f'Genotyper debug: {self.a, self.b, self.c}')

        return self.a, self.b, self.c
    def printer(self, a, b, c):


        weights = [a,b,c]
        print(f"Printer Debug: {a, b, c}")
        if sum(weights) <= 0:
            raise ValueError(f"Bad weights: {weights}")
        self.genotype = random.choices(['aa','Aa', 'AA'], weights=weights, k=1)[0]
        # print
    def save(self):
        print(f"Save Gene {self.gene}")
        print(f"Save Genotype {self.genotype}")
        export[f"Gene {self.gene_count}"]["Genotype"] = self.genotype
        self.gene_count += 1
    def multiplier(self):
        variants = geno_map.get(self.gene, {}).get("Variations", ("",""))
        self.variant = random.choice(variants)
        multipliers = geno_map.get(self.gene, {}).get("Geno", (0, 0, 0))

        match self.genotype:
            case "aa":

                self.multiplicant = multipliers[0]

            case "Aa":

                self.multiplicant = multipliers[1]
            case "AA":

                self.multiplicant = multipliers[2]
        if self.genotype == "Lowered":
            self.multiplicant *= 0.50



        geno_map[f"{self.gene}"]["Multiplier"] = self.multiplicant
        print(f"Multiplier: {self.multiplicant}")
    def export(self):
        return export



if __name__ == "__main__":
    Allele()