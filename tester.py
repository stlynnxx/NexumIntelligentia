import random
import statistics

from GeneticEnginePOC import Allele








handoff = {"store": {"Value Amount": (), "Input Type": "", "String Decimal List": ()},
           "values": [],
           "binaries": {}
           }
response_bank_one = {}
response_bank_two = {}
import_bank = {}
genome = {}
pre_base = 0.0185185185


routing = {
           "Gene Pair 1&2/1": {"Idx": 0,"Genotypes": ("AA","AA"), "Case": 1},
           "Gene Pair 1&2/2": {"Idx": 1,"Genotypes": ("aa", "AA"), "Case": 2},
           "Gene Pair 1&2/3": {"Idx": 2,"Genotypes": ("aa", "aa"), "Case": 3},
           "Gene Pair 1&2/4": {"Idx": 3,"Genotypes": ("AA", "aa"), "Case": 4},
           "Gene Pair 1&2/5": {"Idx": 4,"Genotypes": ("Aa","Aa"), "Case": 5},
           "Gene Pair 1&2/6": {"Idx": 5,"Genotypes": ("AA", "Aa"), "Case": 6},
           "Gene Pair 1&2/7": {"Idx": 6,"Genotypes": ("Aa", "AA"), "Case": 7},
           "Gene Pair 1&2/8": {"Idx": 7,"Genotypes": ("Aa", "aa"), "Case": 8},
           "Gene Pair 1&2/9": {"Idx": 8, "Genotypes": ("aa", "Aa"), "Case": 9},
           # Base 1
           "Gene Pair 3&4/1": {"Idx": 9,"Genotypes": ("AA","AA"), "Pre_Base": 0.0185185185, "Case": 10},
           # Aug 1
           "Gene Pair 3&4/2": {"Idx": 10,"Genotypes": ("aa", "AA"), "Pre_Base": 0.0180180180, "Case": 11},
           "Gene Pair 3&4/3": {"Idx": 11,"Genotypes": ("aa", "aa"), "Pre_Base": 0.01 , "Case": 12},
           "Gene Pair 3&4/4": {"Idx": 12,"Genotypes": ("AA", "aa"), "Case": 13},
           "Gene Pair 3&4/5": {"Idx": 13,"Genotypes": ("Aa","Aa"), "Case": 14},
           "Gene Pair 3&4/6": {"Idx": 14,"Genotypes": ("AA", "Aa"), "Case": 15},
           "Gene Pair 3&4/7": {"Idx": 15,"Genotypes": ("Aa", "AA"), "Case": 16},
           "Gene Pair 3&4/8": {"Idx": 16,"Genotypes": ("Aa", "aa"), "Case": 17},
           "Gene Pair 3&4/9": {"Idx": 17, "Genotypes": ("aa", "Aa"), "Case": 18},
           "Gene Pair 1&3/1": {"Idx": 18,"Genotypes": ("AA","AA"), "Case": 19},
           # Base 2
           "Gene Pair 1&3/2": {"Idx": 19,"Genotypes": ("aa", "AA"), "Case": 20},
            # Aug 2
           "Gene Pair 1&3/3": {"Idx": 20,"Genotypes": ("aa", "aa"), "Case": 21},
           "Gene Pair 1&3/4": {"Idx": 21,"Genotypes": ("AA", "aa"), "Case": 22},
           "Gene Pair 1&3/5": {"Idx": 22,"Genotypes": ("Aa","Aa"), "Case": 23},
           "Gene Pair 1&3/6": {"Idx": 23,"Genotypes": ("AA", "Aa"), "Case": 24},
           "Gene Pair 1&3/7": {"Idx": 24,"Genotypes": ("Aa", "AA"), "Case": 25},
           "Gene Pair 1&3/8": {"Idx": 25,"Genotypes": ("Aa", "aa"), "Case": 26},
           "Gene Pair 1&3/9": {"Idx": 26, "Genotypes": ("aa", "Aa"), "Case": 27},
           "Gene Pair 2&4/1": {"Idx": 27,"Genotypes": ("AA","AA"), "Case": 28},
           "Gene Pair 2&4/2": {"Idx": 28,"Genotypes": ("aa", "AA"), "Case": 29},
           # Base 3
           "Gene Pair 2&4/3": {"Idx": 29,"Genotypes": ("aa", "aa"), "Case": 30},
            # Aug 3
           "Gene Pair 2&4/4": {"Idx": 30,"Genotypes": ("AA", "aa"), "Case": 31},
           "Gene Pair 2&4/5": {"Idx": 31,"Genotypes": ("Aa","Aa"), "Case": 32},
           "Gene Pair 2&4/6": {"Idx": 32,"Genotypes": ("AA", "Aa"), "Case": 33},
           "Gene Pair 2&4/7": {"Idx": 33,"Genotypes": ("Aa", "AA"), "Case": 34},
           "Gene Pair 2&4/8": {"Idx": 34,"Genotypes": ("Aa", "aa"), "Case": 35},
           "Gene Pair 2&4/9": {"Idx": 35, "Genotypes": ("aa", "Aa"), "Case": 36},
           "Gene Pair 2&3/1": {"Idx": 36,"Genotypes": ("AA","AA"), "Case": 37},
           "Gene Pair 2&3/2": {"Idx": 37,"Genotypes": ("aa", "AA"), "Case": 38},
           "Gene Pair 2&3/3": {"Idx": 38,"Genotypes": ("aa", "aa"), "Case": 39},
           # Base 4
           "Gene Pair 2&3/4": {"Idx": 39,"Genotypes": ("AA", "aa"),  "Case": 40},
            # Aug 4
           "Gene Pair 2&3/5": {"Idx": 40,"Genotypes": ("Aa","Aa"),  "Case": 41},
           "Gene Pair 2&3/6": {"Idx": 41,"Genotypes": ("AA", "Aa"),  "Case": 42},
           "Gene Pair 2&3/7": {"Idx": 42,"Genotypes": ("Aa", "AA"),  "Case": 43},
           "Gene Pair 2&3/8": {"Idx": 43,"Genotypes": ("Aa", "aa"),  "Case": 44},
           "Gene Pair 2&3/9": {"Idx": 44, "Genotypes": ("aa", "Aa"),  "Case": 45},
           "Gene Pair 1&4/1": {"Idx": 45,"Genotypes": ("AA","AA"),  "Case": 46},
           "Gene Pair 1&4/2": {"Idx": 46,"Genotypes": ("aa", "AA"),  "Case": 47},
           "Gene Pair 1&4/3": {"Idx": 47,"Genotypes": ("aa", "aa"),  "Case": 48},
           "Gene Pair 1&4/4": {"Idx": 48,"Genotypes": ("AA", "aa"),  "Case": 49},
           # Base 5
           "Gene Pair 1&4/5": {"Idx": 49,"Genotypes": ("Aa","Aa"),  "Case": 50},
            # Aug 5
           "Gene Pair 1&4/6": {"Idx": 50,"Genotypes": ("AA", "Aa"),  "Case": 51},
           "Gene Pair 1&4/7": {"Idx": 51,"Genotypes": ("Aa", "AA"),  "Case": 52},
           "Gene Pair 1&4/8": {"Idx": 52,"Genotypes": ("Aa", "aa"),  "Case": 53},
           "Gene Pair 1&4/9": {"Idx": 53, "Genotypes": ("aa", "Aa"),  "Case": 54},
            # **
            "Gene 1/aa": {"Idx": 54, "Genotypes": ("aa"), "Case": 55},
            # *
            "Gene 1/aA": {"Idx": 55, "Genotypes": ("aA"), "Case": 59},
            # **
            "Gene 1/AA": {"Idx": 56, "Genotypes": ("AA"), "Case": 57},
            # **
            "Gene 2/aa": {"Idx": 57, "Genotypes": ("aa"), "Case": 58},
            # **
            "Gene 2/aA": {"Idx": 58, "Genotypes": ("aA"), "Case": 55},
            # **
            "Gene 2/AA": {"Idx": 59, "Genotypes": ("AA"), "Case": 56},
            # *
            "Gene 3/aa": {"Idx": 60, "Genotypes": ("aa"), "Case": 59},
            # **
            "Gene 3/aA": {"Idx": 61, "Genotypes": ("aA"), "Case": 57},
            # **
            "Gene 3/AA": {"Idx": 62, "Genotypes": ("AA"), "Case": 55},
            # **
            "Gene 4/aa": {"Idx": 63, "Genotypes": ("aa"), "Case": 57},
            # **
            "Gene 4/aA": {"Idx": 64, "Genotypes": ("aA"), "Case": 56},
            # **
            "Gene 4/AA": {"Idx": 65, "Genotypes": ("AA"), "Case": 58},
            # **
            "Gene 5/aa": {"Idx": 66, "Genotypes": ("aa"), "Case": 56},
            # **
            "Gene 5/aA": {"Idx": 67, "Genotypes": ("aA"), "Case": 58},
            # **
            "Gene 5/AA": {"Idx": 68, "Genotypes": ("AA"), "Case": 59},


            "Cases" : {
                1: {"x": pre_base, "y": 3.0},
                2: {"x": pre_base * 2, "y": 2.95, "base": ()},
                3: {"x": pre_base * 3, "y": 2.90, "base": ()},
                4: {"x": pre_base * 4, "y": 2.85},
                5: {"x": pre_base * 5, "y": 2.80},
                6: {"x": pre_base * 6, "y": 2.75, "base": ()},
                7: {"x": pre_base * 7, "y": 2.70, "base": ()},
                8: {"x": pre_base * 8, "y": 2.65, "base": ()},
                9: {"x": pre_base * 9, "y": 2.60},
                10: {"x": pre_base * 10, "y": 3.0},
                11: {"x": pre_base * 11, "y": 2.95},
                12: {"x": pre_base * 12, "y": 2.90},
                13: {"x": pre_base * 13, "y": 2.85},
                14: {"x": pre_base * 14, "y": 2.80},
                15: {"x": pre_base * 15, "y": 2.75},
                16: {"x": pre_base * 16, "y": 2.70},
                17: {"x": pre_base * 17, "y": 2.65},
                18: {"x": pre_base * 18, "y": 2.60},
                19: {"x": pre_base * 19, "y": 3.0},
                20: {"x": pre_base * 20, "y": 2.95},
                21: {"x": pre_base * 21, "y": 2.90},
                22: {"x": pre_base * 22, "y": 2.85},
                23: {"x": pre_base * 23, "y": 2.80},
                24: {"x": pre_base * 24, "y": 2.75},
                25: {"x": pre_base * 25, "y": 2.70},
                26: {"x": pre_base * 26, "y": 2.65},
                27: {"x": pre_base * 27, "y": 2.60},
                28: {"x": pre_base * 28, "y": 3.0},
                29: {"x": pre_base * 29, "y": 2.95},
                30: {"x": pre_base * 30, "y": 2.90},
                31: {"x": pre_base * 31, "y": 2.85},
                32: {"x": pre_base * 32, "y": 2.80},
                33: {"x": pre_base * 33, "y": 2.75},
                34: {"x": pre_base * 34, "y": 2.70},
                35: {"x": pre_base * 35, "y": 2.65},
                36: {"x": pre_base * 36, "y": 2.60},
                37: {"x": pre_base * 37, "y": 3.0},
                38: {"x": pre_base * 38, "y": 2.95},
                39: {"x": pre_base * 39, "y": 2.90},
                40: {"x": pre_base * 40, "y": 2.85},
                41: {"x": pre_base * 41, "y": 2.80},
                42: {"x": pre_base * 42, "y": 2.75, "base": ()},
                43: {"x": pre_base * 43, "y": 2.70, "base": ()},
                44: {"x": pre_base * 44, "y": 2.65, "base": ()},
                45: {"x": pre_base * 45, "y": 2.60},
                46: {"x": pre_base * 46, "y": 3.0, "base": ()},
                47: {"x": pre_base * 47, "y": 2.95, "base": ()},
                48: {"x": pre_base * 48, "y": 2.90, "base": ()},
                49: {"x": pre_base * 49, "y": 2.85},
                50: {"x": pre_base * 50, "y": 2.80},
                51: {"x": pre_base * 51, "y": 2.75, "base": ()},
                52: {"x": pre_base * 52, "y": 2.70, "base": ()},
                53: {"x": pre_base * 53, "y": 2.65, "base": ()},
                54: {"x": pre_base * 54, "y": 2.60},
                # These cases are for the pre-base calculations.
                # We'll fix the order in v1
            },
            "Pre-base Cases": {
                55: {"Gene 1/aa", "Gene 2/aA", "Gene 3/AA"},
                56: {"Gene 4/aA", "Gene 5/aa", "Gene 2/AA"},
                57: {"Gene 1/AA", "Gene 3/aA", "Gene 4/aa"},
                58: {"Gene 2/aa", "Gene 5/aA", "Gene 4/AA"},
                59: {"Gene 3/aa", "Gene 1/aA", "Gene 5/AA"}
            },

            }





pre_bases = {
                # Gene 1/aa
                54: {(0.1, 0.3, 0.5)},
                # Gene 1/aA
                55: {(0.2, 0.4, 0.6)},
                # Gene 1/AA
                56: {(0.3, 0.6, 0.9)},
                # Gene 2/aa
                57: {(0.1, 0.2, 0.3)},
                # Gene 2/aA
                58: {(0.4, 0.5, 0.6)},
                # Gene 2/AA
                59: {(0.7, 0.8, 0.9)},
                # Gene 3/aa
                60: {(0.9, 0.1, 0.8)},
                # Gene 3/aA
                61: {(0.2, 0.7, 0.3)},
                # Gene 3/AA
                62: {(0.6, 0.4, 0.5)},
                # Gene 4/aa
                63: {(0.2,0.4,0.6)},
                # Gene 4/aA
                64: {(0.1,0.3,0.5)},
                # Gene 4/AA
                65: {(0.7,0.8,0.9)},
                # Gene 5/aa
                66: {(0.9, 0.8, 0.7)},
                # Gene 5/aA
                67: {(0.6, 0.5, 0.4)},
                # Gene 5/AA
                68: {(0.3, 0.2, 0.1)}
             }












# final_base = y * x, x = base * case



# The base value should be genetically determined and include some sort of noise signal factor in the determintation
# Augment should be more shaped by experience.
# Emit is the result.
class CognitiveUnit:
    def __init__(self, base, augment):

        self.input = 0
        self.inputs = handoff['values']
        self.emits = []
        self.input = input
        base, augment = base, augment
        self.cluster_size = 8

        self.caller(base, augment)
        self.emits_avg = statistics.mean(self.emits)

    def node(self, input, base, augment):
        input = input

        base = base
        augment = augment
        if input == 0:
            return 0
        val = float(base) / float(input)
        emit = float(augment) * val
        return emit
    def caller(self, base, augment):
        for i in self.inputs:
            self.input = i
            self.emits.append(self.node(self.input, base, augment))


class FrontalLobe:
    def __init__(self):

        self.pre_bases = {}
        self.grab_geno = ""

        self.final_base = 0
        # self.input = 0
        self.inputs = handoff['values']

        self.emit_avg = 0
        self.genotypes = {}
        self.import_bank = {}
        self.a = Allele()
        self.importer()
        self.pre_base_val = self.pre_base()

        self.case_dict = {1: {"x": self.pre_base_val, "y": 3.0},
                          2: {"x": self.pre_base_val * 2, "y": 2.95, "base": ()},
                          3: {"x": self.pre_base_val * 3, "y": 2.90, "base": ()},
                          4: {"x": self.pre_base_val * 4, "y": 2.85},
                          5: {"x": self.pre_base_val * 5, "y": 2.80},
                          6: {"x": self.pre_base_val * 6, "y": 2.75, "base": ()},
                          7: {"x": self.pre_base_val * 7, "y": 2.70, "base": ()},
                          8: {"x": self.pre_base_val * 8, "y": 2.65, "base": ()},
                          9: {"x": self.pre_base_val * 9, "y": 2.60},
                          10: {"x": self.pre_base_val * 10, "y": 3.0},
                          11: {"x": self.pre_base_val * 11, "y": 2.95},
                          12: {"x": self.pre_base_val * 12, "y": 2.90},
                          13: {"x": self.pre_base_val * 13, "y": 2.85},
                          14: {"x": self.pre_base_val * 14, "y": 2.80},
                          15: {"x": self.pre_base_val * 15, "y": 2.75},
                          16: {"x": self.pre_base_val * 16, "y": 2.70},
                          17: {"x": self.pre_base_val * 17, "y": 2.65},
                          18: {"x": self.pre_base_val * 18, "y": 2.60},
                          19: {"x": self.pre_base_val * 19, "y": 3.0},
                          20: {"x": self.pre_base_val * 20, "y": 2.95},
                          21: {"x": self.pre_base_val * 21, "y": 2.90},
                          22: {"x": self.pre_base_val * 22, "y": 2.85},
                          23: {"x": self.pre_base_val * 23, "y": 2.80},
                          24: {"x": self.pre_base_val * 24, "y": 2.75},
                          25: {"x": self.pre_base_val * 25, "y": 2.70},
                          26: {"x": self.pre_base_val * 26, "y": 2.65},
                          27: {"x": self.pre_base_val * 27, "y": 2.60},
                          28: {"x": self.pre_base_val * 28, "y": 3.0},
                          29: {"x": self.pre_base_val * 29, "y": 2.95},
                          30: {"x": self.pre_base_val * 30, "y": 2.90},
                          31: {"x": self.pre_base_val * 31, "y": 2.85},
                          32: {"x": self.pre_base_val * 32, "y": 2.80},
                          33: {"x": self.pre_base_val * 33, "y": 2.75},
                          34: {"x": self.pre_base_val * 34, "y": 2.70},
                          35: {"x": self.pre_base_val * 35, "y": 2.65},
                          36: {"x": self.pre_base_val * 36, "y": 2.60},
                          37: {"x": self.pre_base_val * 37, "y": 3.0},
                          38: {"x": self.pre_base_val * 38, "y": 2.95},
                          39: {"x": self.pre_base_val * 39, "y": 2.90},
                          40: {"x": self.pre_base_val * 40, "y": 2.85},
                          41: {"x": self.pre_base_val * 41, "y": 2.80},
                          42: {"x": self.pre_base_val * 42, "y": 2.75, "base": ()},
                          43: {"x": self.pre_base_val * 43, "y": 2.70, "base": ()},
                          44: {"x": self.pre_base_val * 44, "y": 2.65, "base": ()},
                          45: {"x": self.pre_base_val * 45, "y": 2.60},
                          46: {"x": self.pre_base_val * 46, "y": 3.0, "base": ()},
                          47: {"x": self.pre_base_val * 47, "y": 2.95, "base": ()},
                          48: {"x": self.pre_base_val * 48, "y": 2.90, "base": ()},
                          49: {"x": self.pre_base_val * 49, "y": 2.85},
                          50: {"x": self.pre_base_val * 50, "y": 2.80},
                          51: {"x": self.pre_base_val * 51, "y": 2.75, "base": ()},
                          52: {"x": self.pre_base_val * 52, "y": 2.70, "base": ()},
                          53: {"x": self.pre_base_val * 53, "y": 2.65, "base": ()},
                          54: {"x": self.pre_base_val * 54, "y": 2.60},

                          # final_base = y * x, x = base * case

                          # These cases are for the pre-base calculations.
                          # We'll fix the order in v1
                          55: {"Gene 1/aa", "Gene 2/aA", "Gene 3/AA"},
                          56: {"Gene 4/aA", "Gene 5/aa", "Gene 2/AA"},
                          57: {"Gene 1/AA", "Gene 3/aA", "Gene 4/aa"},
                          58: {"Gene 2/aa", "Gene 5/aA", "Gene 4/AA"},
                          59: {"Gene 3/aa", "Gene 1/aA", "Gene 5/AA"}
                          }




        self.baser()
        self.augment = self.augmenter()
        self.cu_interface()

        # cb = CognitiveBank()




    def importer(self):
        self.import_bank = self.a.export()

        gene_count = 1
        for entry in self.import_bank:
            self.genotypes = self.import_bank[f'Gene {gene_count}']['Genotype']
            gene_count += 1
        # print(f"(Tester)Import: {import_bank}")
    def cu_interface(self):
        cu = CognitiveUnit(self.final_base,self.augment)
        self.emit_avg = cu.emits_avg
        print(f"RESPONSE: {self.emit_avg}")
    def pre_base(self):
        # This will need to get the cases values from routing idx entries 54-68
        # and then pick one at "random" (to be genetically determined later)
        # and get the case value from pre-base cases.
        # Each of the three genes in each possible case in pre-base cases
        # Has an entry in Pre-Base with three corresponding values, hard
        # coded for now and probably to be genetically determined in the future.
        # We will need to average those values and then that will be our pre-base value
        # to be used in the final_base calculation.

        self.grab_cases = []
        self.grab_dict = {}
        self.grabs = []



        self.grab_idx = 54

        sub_count = 1
        num = 1
        self.grab_geno = ""
        self.key = ""
        for x in range(54,69):
            self.grab_geno = {1: "aa", 2: "aA", 3: "AA"}.get(sub_count, "aa")
            self.key = f"Gene {num}/{self.grab_geno}"
            print(f"Key Check: {self.key}")
            self.grab_cases.append(routing.get(self.key))
            sub_count += 1


            if sub_count == 4:
                sub_count = 1
                num += 1
        loop_count = 3
        for x in range(loop_count):
            grabbed_idx = random.choice(self.grab_cases)
            self.grab_dict = grabbed_idx
            self.grabs.append(self.grab_dict.get("Idx"))
        print(f"SELF.GRABS: {self.grabs}")
        self.a = self.grabs[0]
        self.b = self.grabs[1]
        self.c = self.grabs[2]

        self.avg = statistics.mean([self.a, self.b, self.c])


        print(f"**Avg: {self.avg}")
        return self.avg









    def baser(self):



        self.case_one = routing.get("Gene Pair 3&4/1", {}).get("Case", {})
        self.case_two = routing.get("Gene Pair 1&3/2", {}).get("Case", {})
        self.case_three = routing.get("Gene Pair 2&4/3", {}).get("Case", {})
        self.case_four = routing.get("Gene Pair 2&3/4", {}).get("Case", {})
        self.case_five = routing.get("Gene Pair 1&4/5", {}).get("Case", {})
        self.case_one_x, self.case_one_y = self.case_dict[self.case_one]["x"], self.case_dict[self.case_one]["y"]
        self.case_two_x, self.case_two_y = self.case_dict[self.case_two]["x"], self.case_dict[self.case_two]["y"]
        self.case_three_x, self.case_three_y = self.case_dict[self.case_three]["x"], self.case_dict[self.case_three]["y"]
        self.case_four_x, self.case_four_y = self.case_dict[self.case_four]["x"], self.case_dict[self.case_four]["y"]
        self.case_five_x, self.case_five_y = self.case_dict[self.case_five]["x"], self.case_dict[self.case_five]["y"]
        self.base_one = float(self.case_one_x) * float(self.case_one_y)
        self.base_two = float(self.case_two_x) * float(self.case_two_y)
        self.base_three = float(self.case_three_x) * float(self.case_three_y)
        self.base_four = float(self.case_four_x) * float(self.case_four_y)
        self.base_five = float(self.case_five_x) * float(self.case_five_y)
        self.final_base = statistics.fmean([self.base_one, self.base_two, self.base_three,
                                          self.base_four, self.base_five])
        # print(f"Final Base: {self.final_base}")
    def augmenter(self):
        case_one = routing.get("Gene Pair 3&4/2", {}).get("Case", {})
        case_two = routing.get("Gene Pair 1&3/3", {}).get("Case", {})
        case_three = routing.get("Gene Pair 2&4/4", {}).get("Case", {})
        case_four = routing.get("Gene Pair 2&3/5", {}).get("Case", {})
        case_five = routing.get("Gene Pair 1&4/6", {}).get("Case", {})
        case_one_x, case_one_y = self.case_dict[case_one]["x"], self.case_dict[case_one]["y"]
        case_two_x, case_two_y = self.case_dict[case_two]["x"], self.case_dict[case_two]["y"]
        case_three_x, case_three_y = self.case_dict[case_three]["x"], self.case_dict[case_three]["y"]
        case_four_x, case_four_y = self.case_dict[case_four]["x"], self.case_dict[case_four]["y"]
        case_five_x, case_five_y = self.case_dict[case_five]["x"], self.case_dict[case_five]["y"]
        aug_one = float(case_one_x) * float(self.case_one_y)
        aug_two = float(case_two_x) * float(self.case_two_y)
        aug_three = float(case_three_x) * float(self.case_three_y)
        aug_four = float(case_four_x) * float(self.case_four_y)
        aug_five = float(case_five_x) * float(self.case_five_y)
        self.augment = statistics.fmean([aug_one, aug_two, aug_three, aug_four, aug_five])
        return self.augment
class CognitiveBank(FrontalLobe):
    # For the POC design we want 64 units overall in the bank,
    # with 32 per vault.
    # if the overall vault size is 32 and the clusters are composed of 8 nodes each then 4 needs
    # to be the size value for the vaults.
    def vault_one(self, base,augment,emit, size=4):
        base = base
        augment = augment
        emit = emit
        size = size
        for x in range(size):
            FrontalLobe.cu.Node(base, augment, emit)
    def vault_two(self, base,augment,emit, size=4):
        base = base
        augment = augment
        emit = emit
        size = size
        for x in range(size):
            FrontalLobe.cu.Node()




        # print(f"Routing Print Check: Gene One: {self.gene_1}, Gene Two: {self.gene_2} 3: {self.gene_3}, 4: {self.gene_4}, 5: {self.gene_5}")






class Hippocampus:
    def __init__(self):
        self.string_decimal_list = []
        self.binary_idx = 0
        # self.process()
        self.encode()
        # self.second_process()
        self.process()



    # def second_process(self):
        # for val in handoff['store']['String Decimal List']:
            # print(f"Second Process Print: {val}")
        # print('String Decimal List:', handoff['store']['String Decimal List'])
            # int(val)
            # avg_set = [val]
        # averaged = statistics.mean(avg_set)
        # print(averaged)
    def encode(self):
        user_in = input("Input: ")
        input_type = type(user_in)
        for char in user_in:
            self.string_decimal_list.append(ord(char))
        handoff["store"]["Input Type"]= input_type
        # handoff['store']["String Decimal List"] = self.string_decimal_list
        self.string_decimal_list = [ord(char) for char in user_in]
        for val, char in enumerate(self.string_decimal_list):
            handoff['values'].append(char)
        # print(f"HANDOFF STORE: {handoff['store']['String Decimal List']}")

    def process(self):
        print_count = 1
        for num in handoff['values']:
            # print(f"Values: {handoff['values']}")
            # print(f"Process Print {print_count}: {num}")
            if 48 <= num < 53:
                # print(f'Num: {num}')
                handoff['binaries'][f'binary idx {num}'] = 0
                print_count += 1
            elif 53 <= num < 58:
                # print(f'Num: {num}')
                handoff['binaries'][f'binary idx {num}'] = 1
                print_count += 1
            # print(f'---final: {handoff['binaries']}')


if __name__ == "__main__":
    Hippocampus()
    FrontalLobe()