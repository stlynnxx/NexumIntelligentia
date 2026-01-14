import statistics
from dataclasses import dataclass

from GeneticEnginePoc import Allele








handoff = {"store": {"Value Amount": (), "Input Type": "", "String Decimal List": ()},
           "values": [],
           "binaries": {}
           }
response_bank_one = {}
response_bank_two = {}
import_bank = {}
genome = {}
base = 0.0185185185


routing = {"Gene Pair 1&2/1": {"Idx": 0,"Genotypes": ("AA","AA"), "Case": 1},
           "Gene Pair 1&2/2": {"Idx": 1,"Genotypes": ("aa", "AA"), "Case": 2},
           "Gene Pair 1&2/3": {"Idx": 2,"Genotypes": ("aa", "aa"), "Case": 3},
           "Gene Pair 1&2/4": {"Idx": 3,"Genotypes": ("AA", "aa"), "Case": 4},
           "Gene Pair 1&2/5": {"Idx": 4,"Genotypes": ("Aa","Aa"), "Case": 5},
           "Gene Pair 1&2/6": {"Idx": 5,"Genotypes": ("AA", "Aa"), "Case": 6},
           "Gene Pair 1&2/7": {"Idx": 6,"Genotypes": ("Aa", "AA"), "Case": 7},
           "Gene Pair 1&2/8": {"Idx": 7,"Genotypes": ("Aa", "aa"), "Case": 8},
           "Gene Pair 1&2/9": {"Idx": 8, "Genotypes": ("aa", "Aa"), "Case": 9},
           # Base 1
           "Gene Pair 3&4/1": {"Idx": 9,"Genotypes": ("AA","AA"), "Case": 10},

           "Gene Pair 3&4/2": {"Idx": 10,"Genotypes": ("aa", "AA"),"Case": 11},
           "Gene Pair 3&4/3": {"Idx": 11,"Genotypes": ("aa", "aa"), "Case": 12},
           "Gene Pair 3&4/4": {"Idx": 12,"Genotypes": ("AA", "aa"), "Case": 13},
           "Gene Pair 3&4/5": {"Idx": 13,"Genotypes": ("Aa","Aa"), "Case": 14},
           "Gene Pair 3&4/6": {"Idx": 14,"Genotypes": ("AA", "Aa"), "Case": 15},
           "Gene Pair 3&4/7": {"Idx": 15,"Genotypes": ("Aa", "AA"), "Case": 16},
           "Gene Pair 3&4/8": {"Idx": 16,"Genotypes": ("Aa", "aa"), "Case": 17},
           "Gene Pair 3&4/9": {"Idx": 17, "Genotypes": ("aa", "Aa"), "Case": 18},
           "Gene Pair 1&3/1": {"Idx": 18,"Genotypes": ("AA","AA"), "Case": 19},
           # Base 2
           "Gene Pair 1&3/2": {"Idx": 19,"Genotypes": ("aa", "AA"), "Case": 20},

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

           "Gene Pair 1&4/6": {"Idx": 50,"Genotypes": ("AA", "Aa"),  "Case": 51},
           "Gene Pair 1&4/7": {"Idx": 51,"Genotypes": ("Aa", "AA"),  "Case": 52},
           "Gene Pair 1&4/8": {"Idx": 52,"Genotypes": ("Aa", "aa"),  "Case": 53},
           "Gene Pair 1&4/9": {"Idx": 53, "Genotypes": ("aa", "Aa"),  "Case": 54},}








# final_base = y * x, x = base * case

cases = {1: {"x": base, "y": 3.0},
         2: {"x": base * 2, "y": 2.95, "base": ()},
         3: {"x": base * 3, "y": 2.90, "base": ()},
         4: {"x": base * 4, "y": 2.85},
         5: {"x": base * 5, "y": 2.80},
         6: {"x": base * 6, "y": 2.75, "base": ()},
         7: {"x": base * 7, "y": 2.70, "base": ()},
         8: {"x": base * 8, "y": 2.65, "base": ()},
         9: {"x": base * 9, "y": 2.60},
         10: {"x": base * 10, "y": 3.0},
         11: {"x": base * 11, "y": 2.95},
         12: {"x": base * 12, "y": 2.90},
         13: {"x": base * 13, "y": 2.85},
         14: {"x": base * 14, "y": 2.80},
         15: {"x": base * 15, "y": 2.75},
         16: {"x": base * 16, "y": 2.70},
         17: {"x": base * 17, "y": 2.65},
         18: {"x": base * 18, "y": 2.60},
         19: {"x": base * 19, "y": 3.0},
         20: {"x": base * 20, "y": 2.95},
         21: {"x": base * 21, "y": 2.90},
         22: {"x": base * 22, "y": 2.85},
         23: {"x": base * 23, "y": 2.80},
         24: {"x": base * 24, "y": 2.75},
         25: {"x": base * 25, "y": 2.70},
         26: {"x": base * 26, "y": 2.65},
         27: {"x": base * 27, "y": 2.60},
         28: {"x": base * 28, "y": 3.0},
         29: {"x": base * 29, "y": 2.95},
         30: {"x": base * 30, "y": 2.90},
         31: {"x": base * 31, "y": 2.85},
         32: {"x": base * 32, "y": 2.80},
         33: {"x": base * 33, "y": 2.75},
         34: {"x": base * 34, "y": 2.70},
         35: {"x": base * 35, "y": 2.65},
         36: {"x": base * 36, "y": 2.60},
         37: {"x": base * 37, "y": 3.0},
         38: {"x": base * 38, "y": 2.95},
         39: {"x": base * 39, "y": 2.90},
         40: {"x": base * 40, "y": 2.85},
         41: {"x": base * 41, "y": 2.80},
         42: {"x": base * 42, "y": 2.75, "base": ()},
         43: {"x": base * 43, "y": 2.70, "base": ()},
         44: {"x": base * 44, "y": 2.65, "base": ()},
         45: {"x": base * 45, "y": 2.60},
         46: {"x": base * 46, "y": 3.0, "base": ()},
         47: {"x": base * 47, "y": 2.95, "base": ()},
         48: {"x": base * 48, "y": 2.90, "base": ()},
         49: {"x": base * 49, "y": 2.85},
         50: {"x": base * 50, "y": 2.80},
         51: {"x": base * 51, "y": 2.75, "base": ()},
         52: {"x": base * 52, "y": 2.70, "base": ()},
         53: {"x": base * 53, "y": 2.65, "base": ()},
         54: {"x": base * 54, "y": 2.60},
    }
# The base value should be genetically determined and include some sort of noise signal factor in the determintation
# Augment should be more shaped by experience.
# Emit is the result.
# class CognitiveUnit:
   # def __init__(self, base, augment, emit):
    #    base, augment, emit = base, augment, emit
    #    self.cluster_size = 8
    #    for x in self.cluster_size:
    #        self.node(base, augment, emit)

    #    def node(self, base, augment, emit):
    #        base = base float
    #        augment = augment float
    #        emit = emit float


# Rough gene pairings-
#  -1&2- Proto Signal
#  -1&3- Proto Base
#  -1&4-
#
#  -2&3- Proto Base
#  -2&4- Proto Signal

class FrontalLobe:
    def __init__(self):
        # cu = CognitiveUnit()
        self.a = Allele()
        self.importer()
        # self.routing()
        self.baser()
    def importer(self):
        import_bank = self.a.export()
        print(f"(Tester)Import: {import_bank}")
    def baser(self):
        self.case_one = routing.get("Gene Pair 3&4/1", {}).get("Case", {})
        self.case_two = routing.get("Gene Pair 1&3/2", {}).get("Case", {})
        self.case_three = routing.get("Gene Pair 2&4/3", {}).get("Case", {})
        self.case_four = routing.get("Gene Pair 2&3/4", {}).get("Case", {})
        self.case_five = routing.get("Gene Pair 1&4/5", {}).get("Case", {})
        self.case_one_x, self.case_one_y = cases[self.case_one]["x"], cases[self.case_one]["y"]
        self.case_two_x, self.case_two_y = cases[self.case_two]["x"], cases[self.case_two]["y"]
        self.case_three_x, self.case_three_y = cases[self.case_three]["x"], cases[self.case_three]["y"]
        self.case_four_x, self.case_four_y = cases[self.case_four]["x"], cases[self.case_four]["y"]
        self.case_five_x, self.case_five_y = cases[self.case_five]["x"], cases[self.case_five]["y"]
        self.base_one = self.case_one_x * self.case_one_y
        self.base_two = self.case_two_x * self.case_two_y
        self.base_three = self.case_three_x * self.case_three_y
        self.base_four = self.case_four_x * self.case_four_y
        self.base_five = self.case_five_x * self.case_five_y
        self.final_base = statistics.mean([self.base_one, self.base_two, self.base_three,
                                          self.base_four, self.base_five])
        print(f"Final Base: {self.final_base}")
# class CognitiveBank(FrontalLobe):
    # For the POC design we want 64 units overall in the bank,
    # with 32 per vault.
    # def vault_one(self, size=32):
        # for num in size:
            # cu.Node()





        # print(f"Routing Print Check: Gene One: {self.gene_1}, Gene Two: {self.gene_2} 3: {self.gene_3}, 4: {self.gene_4}, 5: {self.gene_5}")






class Hippocampus:
    def __init__(self):
        self.string_decimal_list = []
        self.binary_idx = 0
        self.process()
        self.encode()
        self.second_process()
        self.process()



    def second_process(self):
        for val in handoff['store']['String Decimal List']:
            print(f"Second Process Print: {val}")
        print('String Decimal List:', handoff['store']['String Decimal List'])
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
        print(handoff['store']['String Decimal List'])

    def process(self):
        print_count = 1
        for num in handoff['values']:
            print(f"Values: {handoff['values']}")
            print(f"Process Print {print_count}: {num}")
            if 48 <= num < 53:
                print(f'Num: {num}')
                handoff['binaries'][f'binary idx {num}'] = 0
                print_count += 1
            elif 53 <= num < 58:
                print(f'Num: {num}')
                handoff['binaries'][f'binary idx {num}'] = 1
                print_count += 1
            print(f'final: {handoff['binaries']}')


if __name__ == "__main__":
    Hippocampus()
    FrontalLobe()