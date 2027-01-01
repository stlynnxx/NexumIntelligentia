import random
import operator
import statistics
from asyncio.windows_events import NULL
from operator import truediv

from main import allele

#Start off with debugging

#melanin_top needs to be set by TYR
#TYRP1 should increase melanin based on dominance
#OCA2 regulated overall melanin potential, common in blondes. Also regulates overall melanin potential for eyes
#ASIP pushes hair towards red - red should be more midrange on color scale
#KITLG Darkens hair in proportion to expression
#MC1R interacts with ASIP to make either red or strawberry blonde- the more of an influence ASIP has, the more red the hair should be

#Eyes-
#OCA2 Determines overall melanin potential
#HERC2 determines actual production
#We may need to group like polygenic genes together with a flag/key; e.g all genes involved in hair receive the same flag/key

#We should plan to calculate height similarly to other polygenic traits thus far, but across more individual traits. We should do
#an average of calculated weights deciding a potetential or possible height? Should we handle height similar to melanina and have a height_top and an actual height?
#realized height should be dynamic through "childhood"
#Growth hormone production needs to be it's own variable in realized height


#We need to, at some point, customize each Gene's Geno entries

# Gene Idx 22 needs assigned
geno_map = {
    "Cog_Genes": {

    #Associated with episodic memory preformance
    # - Engram retention.
    # - Memory consolidation.
    # - Reinforcement of associations.
    # - Reliability of memory retrieval.
    "KIBRA": {"Idx": 3,"Geno": (0.01,0.09,0.1),  "mono_variants": (), "oli_variants": (), "poly_variants": ()},


    #NMDA receptor function, important for learning and memory
    #- Sensitivity to incoming information.
    #- Threshold for forming new associations.
    #- Learning from repeated stimulation.
    #- Strengthening or modifying existing engrams.
    "GRIN2B" : {"Idx": 16,"Geno": (0.01,0.09,0.1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},

    "Network_Parameters": {

        # ASPM Influencs total brain size. Mutations cause microcephaly.
        #- Initial cognitive unit population.
        #- Potential size of the cognitive substrate.
        #- Regulation of cognitive unit generation.
        "ASPM": {"Idx": 51, "Geno": (0.01, 0.09, 0.1), "Variations": ("normal", "lowered")},

        #- Regulation of cognitive unit generation.
        #- Developmental timing.
        #- Coordination of cognitive substrate expansion.
        # MCPH1 regulates brain development timing, and it tied to cortical volume.
        "MCUPH1": {"Idx": 51, "Geno": (0.01, 0.09, 0.1), "Variations": ("normal", "lowered")},

        #- Duration of neurogenesis.
        #- Potential for cognitive substrate expansion.
        #- Developmental growth limits.
        #- Continued generation of cognitive units after initialization
        #Based on the human NOTCH2NL which Extends Neurogenesis, which leads to a thicker cortex
        "NOTCH2CU": {"Idx": 52, "Geno": (0.01, 0.09, 0.1)},

        # - Cognitive connection density.
        # - Duration of developmental plasticity.
        # - Rate of cognitive maturation.
        # - Continued adaptability.
        # In the notch method, this influences secondary_rate
        # SRGAP2C slows synaptic maturation whihxh can lead to prolonged plasticity and possibly higher cognition.
        "SRGAP2C": {"Idx": 53, "Geno": (0.01, 0.09, 0.1)},

        #- Cognitive development rate.
        # - Formation of new cognitive connections.
        # #- Adaptability throughout the agent's lifetime.
        # #- Expansion of the cognitive substrate.
        "BDNFF" : {"Idx": 7,"Geno": (0.01,0.09,0.1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},
    },



    },
    # The SRY varitation will affect SOX9 which will affect testosterone production
    # "SRY": {"Idx": 0,"Geno": (0.25,0.50,0.75), "SRY Active": (0,1), "Variations": ("normal", "lowered")},
    "SOX9" : {"Idx": 1,"Geno": (0.05,0.1,0.25), "Normal Geno": (0.01,0.09,0.1), "Lowered Geno": (0.0075,0.675,0.75), "Variations": ("normal", "lowered")},
    "DAX1" : {"Idx": 2,"Geno": (0.01,0.09,0.1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},

    #Dopamine receptors; reward sensitivity, attention, novelty seeking behavior, along with D
    "Empty01" : {"Idx": 4,"Geno": (0.01,0.09,0.1),  "mono_variants": (), "oli_variants": (), "poly_variants": ()},
    "Empty02" : {"Idx": 5,"Geno": (0.01,0.09,0.1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},
    "MAOA" : {"Idx": 6,"Geno": (0.01,0.09,0.1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},

    #MC1R interacts with ASIP to make either red or strawberry blonde- the more of an influence ASIP has, the more red the hair should be
    "MC1R" : {"Idx": 8,"Geno": (0.01,0.09,0.1), "Hair": (0.20,0.40,0.60), "mono_variants": (), "oli_variants": (), "poly_variants": ()},
    "HERC2": {"Idx": 10,"Melanin": (1,.50,.25),"Geno": (1.1,1.5,1.5), "Hair": (1,0.50,0.25), "mono_variants": (), "oli_variants": (), "poly_variants": ()},
    # TYR is essential in melanin production. OCA1A variation is a complete lack of melanin; OCA1B is a partial loss of melanin, often
    # with age
    # A reduced activity varition leads to slightly lowered skin pigment; increased in function raises melanin and is extremely rare
    # TYR variations also impact other melanin based attributes; lowered TYR activity lowers melanin in kind and effects eye color. This also reflects within
    # hair color
    # These weights are 100% random and do not reflect what they should be in any manner
    "TYR"  : {"Idx": 11,"Geno": (0.01,0.09,0.1), "Hair": (0.25,0.50,1), "Variations": ("OCA1A", "OCA1B","Reduction", "Gain"), "Method": "tyr", "Weights": (0.08,0.10,0.15,0.01)},
    #Foxp2 - critical in speech and language development
    "FOXP2" : {"Idx": 12,"Geno": (0.01,0.09,0.1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},
    "HBB"  : {"Idx": 13,"Geno": (0.01,0.09,0.1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},
    "PAH"  : {"Idx": 14,"Geno": (0.01,0.09,0.1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},
    "HTT"  : {"Idx": 15,"Geno": (0.01,0.09,0.1), "mono_variants": ("normal", "expanded"), "oli_variants": (), "poly_variants": ()},


                 #Neurotransmitter release and linked to learning ability
                 "SNAP25" : {"Idx": 17,"Geno": (0.01,0.09,0.1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},

                 "HMGA2" : {"Idx": 18,"Geno": (0.01,0.09,0.1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},

                 "FTO"   : {"Idx": 19,"Geno": (0.01,0.09,0.1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},
                 "Empty03" : {"Idx": 20,"Geno": (0.01,0.09,0.1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},
                 "CHD8" : {"Idx": 21,"Geno": (0.01,0.09,0.1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},
                 "EMPTY" : {"Idx": 22,"Geno": (0.01,0.09,0.1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},
                 "DISC1" : {"Idx": 23,"Geno": (0.01,0.09,0.1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},
                 "APOE" : {"Idx": 24,"Geno": (0.01,0.09,0.1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},
                 "CYP2D6" : {"Idx": 25,"Geno": (0.01,0.09,0.1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},
                 "F8" : {"Idx": 26,"Geno": (0.01,0.09,0.1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},

                 #GDF5 is involved in bone and cariledge production
                 "GDF5" : {"Idx": 27,"Geno": (0.01,0.09,0.1), "Height": (0.25,1.00,1.75),  "mono_variants": (), "oli_variants": (), "poly_variants": ()},

                 "ACAN" : {"Idx": 28,"Geno": (0.01,0.09,0.1),  "mono_variants": (), "oli_variants": (), "poly_variants": ()},
                 #The FGFR3 variant causes dwarfism
                 "FGFR3" : {"Idx": 29,"Geno": (0.01,0.09,0.1),"Height": (0.20,0.60,0.80), "Variations" : ("normal", "variant")},
                 #IGF1 overexpression is relevant in cancer development; defeciency casuses growth failure and potentially immune system issues
                 "IGF1" : {"Idx": 30,"Geno": (0.01,0.09,0.1),"Height": (0.20,1.00,1.50), "mono_variants": (), "oli_variants": (), "poly_variants": ()},
                 #IGF2 is mostly involved in fetal devopment; overexpression leads to overgrowth and increased cancer risk, underexpression leads to asymmetry
                 #IGF2 is imprinted paternally
                 #IGF2 limited by H19
                 "IGF2" : {"Idx": 40, "Geno" : (0.01,0.09,0.1),"Birth Weight": (3,6,13), "Imprint" : (0,1), "Mods": (0.50,0.25,0.03), "Height" : (0.25,1.00,1.75), "mono_variants" : (), "oli_variants" :(), "poly_variants" : ()},
                 #Beckwith-Wiedemann Syndrome (BWS): Overexpression
                 #Silver-Russell Syndrome (SRS): Reduced expression causes growth restriction and asymmetry.
                 #IGF1R binds to IGF1 and IGF2 to mediate their impact on growth
                 "IGF1R" : {"Idx": 31,"Geno": (0.01,0.09,0.1),"Height": (1.50,1.00,0.25),"mono_variants": (), "oli_variants": (), "poly_variants": ()},
                 #IGFBP3 binds to IGF1 and IGF2 and limits their availabilty and half-life
                 "IGFBP3" : {"Idx": 42, "Geno" : (0.01,0.09,0.1), "Height": (1.50,1.00,0.25), "mono_variants" : (), "oli_variants" : (), "poly_variants" : ()},

                 #SHOX deletion or mutation causes growth disorders
                 #SHOX: "Heterozygous mutation AKA 0" is an abstraction/generalization of Léri-Weill Dyschondrosteosis, causing slightly shorter stature.
                 #  "Homozygous Mutation AKA 1" is  Langer Mesomelic Dysplasia, causing severe short stature.
                 #  "ISS AKA 2" is a SHOX defeciency causing mildly shorter stature
                 # ADDED
                 "SHOX" : {"Idx": 32,"Geno": (0.01,0.09,0.1), "Height": (1.50,1.00,0.25), "Variations": ("Heterozygous Mutation","Homozygous Mutation","ISS", "Normal")},
                 #SOCS2 signals growth hormone production
                 "SOCS2" : {"Idx": 33,"Geno": (0.01,0.09,0.1),"HGH": (6,8,14),"Height": (1.50, 1.00, 0.50), "mono_variants": (), "oli_variants": (), "poly_variants": ()},

                 "NPPC" : {"Idx": 34,"Geno": (0.01,0.09,0.1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},
                 #CDK6 is involved in cell cycle regulation and indirectly plays into height- maybe consider removing it's height keys
                 "CDK6" : {"Idx": 35,"Geno": (0.01,0.09,0.1), "Height": (1.50,1.00,0.25), "mono_variants": (), "oli_variants": (), "poly_variants": ()},

                 #TYRP1 should increase melanin based on dominance
                 "TYRP1" : {"Idx": 36,"Melanin": (0,10), "Geno": (0.01,0.09,0.1), "Hair": (0.25,1,1.50), "mono_variants": (), "oli_variants": (), "poly_variants": ()},


                 #ASIP pushes hair towards red - red should be more midrange on color scale, ADDED
                 "ASIP" : {"Idx": 37,"Geno": (0.01,0.09,0.1), "Hair": (0.25,0.50,1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},

                 #KITLG Darkens hair in proportion to expression, ADDED
                 "KITLG" : {"Idx": 38, "Geno": (0.01,0.09,0.1), "Hair": (0.25,0.50,1), "mono_variants": (), "oli_variants": (), "poly_variants": ()},
                 #Regulates IGF2 When H19 is active, it suppresses IGF2, reducing fetal growth.
                 "H19" : {"Idx": 39, "Geno": (0.01,0.09,0.1), "Imprint": (0,1), "Birth Weight": (0.25,0.50,0.75), "Birth Weight Mod": (0.10,0.20,0.50), "mono_variants": (), "oli_variants": (), "poly_variants": ()},
                 #ADCY5 influences glucose metabolism and type 2 diabetes risk later in life, generalized role in birth weight
                 "ADCY5" : {"Idx": 40, "Geno": (0.01,0.09,0.1), "Birth Weight": (3,6,13), "mono_variants": (), "oli_variants": (), "poly_variants": ()},

                 "LEP" : {"Idx": 41, "Geno": (0.01,0.09,0.1), "Fetal Energy Signaling": (3,6,13), "mono_variants": (), "oli_variants": (), "poly_variants": ()},

                 #NPY stimulates lyrics, AGRP increases feeding behavior, POMC suppresses appetite
                 #These will eventually be used to determine a hunger value, although this is irrelevant in intial birth weight so I am coming back to it later
                 "NPY": {"Idx": 42, "Geno": (0.01,0.09,0.1), "Hunger": (3,6,9)},
                 "AGRP": {"Idx": 43, "Geno": (0.01,0.09,0.1), "Hunger": (3,6,9)},
                 "POMC": {"Idx": 44, "Geno": (0.01,0.09,0.1), "Hunger": (3,6,9)},
                 "FGF9": {"Idx": 45, "Geno": (0.01, 0.09, 0.1), "Variations": ("normal", "lowered")},
                 "OCA2": {"Idx": 46, "Geno": (0.01, 0.09, 0.1), "Variations": ("normal", "lowered")},
                 "SF1": {"Idx": 47, "Geno": (0.01, 0.09, 0.1), "Variations": ("normal", "lowered")},
                 "WNT4": {"Idx": 48, "Geno": (0.01, 0.09, 0.1), "Variations": ("normal", "lowered")},
                 "RSP01": {"Idx": 49, "Geno": (0.01, 0.09, 0.1), "Variations": ("normal", "lowered")},
                 "IGF2R": {"Idx": 50, "Geno": (0.01, 0.09, 0.1), "Variations": ("c.500", "c.900", "Intron Variants", "Deletion")},



                  # NRXN1 is involved in organizing synaptic connections
                  "NRXN1": {"Idx": 54, "Geno": (0.01, 0.09, 0.1)},
                  "NLGN": {"Idx": 55, "Geno": (0.01, 0.09, 0.1)},
                  "SHANK1": {"Idx": 56, "Geno": (0.01, 0.09, 0.1)},
                  "SHANK2": {"Idx": 57, "Geno": (0.01, 0.09, 0.1)},
                  "SHANK3": {"Idx": 58, "Geno": (0.01, 0.09, 0.1)},
                  "COMT": {"Idx": 59, "Geno": (0.01, 0.09, 0.1) , "Variations": ("Val", "Met")},
                  "DRD2": {"Idx": 60, "Geno": (0.01, 0.09, 0.1)},
                  "DRD4": {"Idx": 61, "Geno": (0.01, 0.09, 0.1)},
                  "DAT1": {"Idx": 62, "Geno": (0.01, 0.09, 0.1)},



                 }
enhancers = { "TESCO": {"Idx": 0}, # Responds to SRY and SF1, produces intital SOX9 surge in XY, Enables SOX9 to overcome DAX1
              "Enh13": {"Idx": 1}, # Controls baseline chromatin accessibility of the entire SOX9 locus,Ensures the SOX9 region is “open” and ready to activate,Required for the positive-feedback loop between SOX9 + FGF9
              "eALDI" : {"Idx": 2}, # Works pre-SRY to keep SOX9 at low baseline levels, Cooperates with TESCO after SRY appears, Is SF1-dependent (so DAX1 weakens it indirectly)


}
trait_map = {
    "eye_color": {"Genes": ["OCA2", "HERC2"], "Methods": "eye_melanin_val_gen"},
    "hair_color": {"Genes": ["MC1R", "TYR", "ASIP", "KITLG"], "Methods": "hair_melanin_val_gen"},
    "height": {"Gene": ["SHOX", "IGF1", "IGF2", "GDF5", "SOCS2"], "Methods": "heighter"},
    "birth_weight": {"Genes": ["ADYP", "LEP", "SOCS2", "IGF1", "H19"], "Methods": "birth_weight_checker"},
    "sex": {"Genes": ["X", "Y"], "Methods": ["xy"]}
}

completed_genes = {}

variations = ["SRY", "TYR", "HTT", "FGFR3", "SHOX"]

sex_chromsome_conditions = {
    "XXY" : {"Condition": "Klinefelter Syndrome", "Sex": "Male", "Height Mod": 3}, #reduced fertility, possible developmental delays
    "XXX" : {"Condition": "Triple X Syndrome", "Sex": "Female", "Height Mod": (0.50,1,3)}, #generally asymptomatic
    "XXXX" : {"Condition": "Tertasomy X", "Sex": "Female"}, #Devolpmental delay, skeletal/facial differences, more pronounced symptoms
    "XXXXX" : {"Condition": "Pentasomy X", "Sex": "Female"},  #Intellectual disability, facial,skeletal differences
}
disorders = {
    "Klinefelter Syndrome": { "Height Mod": (3,3,3), "Intersex": (0,1)},
    "Triple X Syndrome": { "Height Mod": (0.50,1,3)},
    "Tetrasomy X": { "CU Mod" : (0.1,0.2,0.5)}, #Devolpmental delay, skeletal/facial differences, more pronounced symptoms
    "Pentasomy X": { "CU Mod": (0.5,0.7,0.10)}, #Intellectual disability, facial,skeletal differences
    "Turner Syndrome": {"Intersex": (0,1)} #Generally in people AFAB missing an X chromosome


}
melanin_dict = {

    (0.23) : {"Hair Color" : "Grey"},
    ##
    (0.3) : {"Eye Color" : "Grey"},
    ##
    (0.35) : {"Eye Color" :  "Light Blue"},
    ##
    (0.4) : {"Eye Color" : "Blue"},
    ##
    (0.45) : {"Eye Color" : "Light Green"},
    ##
    (0.50) : {"Eye Color" : "Green"},
    ##
    (0.55) : {"Eye Color" : "Hazel"},
    ##
    (0.6) : {"Hair Color" : "Platinum", "Eye Color" : "Amber"},

    ##
    (0.7) : {"Eye Color" : "Brown"},

    ##
    (0.8) : {"Eye Color" : "Dark Brown"},

    (1.15) : {"Hair Color": "Blonde"},
    (1.25) : {"Hair Color": "Strawberry Blonde"},
    (2.2) : {"Hair Color" : "Red Orange"},
    (2.6) : {"Hair Color": "Copper"},
    (3.7) : {"Hair Color" : "Brown"},
    (3.9) : {"Hair Color" : "Dark Brown", "Eye Color" : "Brown"},
    (5.4) : {"Hair Color" : "Black", "Eye Color": "Dark Brown"},

}

dom_dict = {
    "aa": {"Val": 0, "Operand": operator.mul, "Label": "Homozygous"},
    "Aa": {"Val": 1, "Operand": operator.add, "Label": "Heterozygous"},
    "AA": {"Val": 2, "Operand": operator.add, "Label": "Homozygous"},
}
height_genes = {
    "IGF1", "IGF2", "GDF5", "SOCS2", "SHOX"}
polygene_attributes = {"eye_color", "hair_color", "height", "birth_weight", "sex" }




class Allele:
    def __init__(self):
        pheno_attribute = {
            "CU_Capacity": ["NOTCH2NL"]
        }
        self.imprint_flag = False
        self.imprints = ["igf2"]
        self.variation_bool = False
        self.OCA1A_bool = False
        self.melanin_top = 0
        self.melanin_range = self.melanin_ranger()
        self.genes = trait_map.get(pheno_attribute, {}).get("Genes", "")
        for gene in self.genes:
            self.gene_roller(gene)



        #self.gene = genes
        self.pheno_attribute = pheno_attribute
        self.eye_melanin_val = 0


        for gene in self.gene:
            setattr(self,f"{gene}_geno",self.genotyper(gene))
        for gene in self.gene:
            if gene in variations:
                self.gene_variation(gene)

        self.gene_variation_assigner(self.gene)
        self.gene_variation("mono_variants",0,0,0, 0)
        self.checker()
        #self.melanin_ranger()
        #self.eye_melanin_val_gen()




        #General\Universal
        #self.dominance = self.genotyper()
        self.effect = ""

        #self.melanin_score = 5.50


        #disorders
        self.shox_disorder = ""


        self.imprinted = False
        #Height
        self.height_num_one = 0
        self.height_num_two = 0
        self.height_num_three = 0
        self.shox_mod = 0
        self.height_a = 0
        self.height_b = 0
        self.height_c = 0
        self.height_var_mod = 0
        self.dwarfism_bool = False
        self.dwarfism_mod = 0
        self.fgfr3_mod = 0
        self.sry_mod = 0
        self.fgf9_active = False
        self.sf1_active = False
        self.sox9_active = False
        self.igf_ii = 0



        #Eyes and hair
        #self.eye_melanin_val = self.eye_melanin_val_gen()
        self.eye_color = ""
        self.eye_melanin_value = 0
        self.hair_melanin_value = 0
        self.oca2_mod = 0
        self.herc2_mod = 0

        self.hair_color = ""

        self.asip_score = 0
        self.asip_score_two = 0


        self.height_base = 3
        self.height_mod_one = 0
        self.height_mod_two = 0
        self.height_mod_three = 0
        self.igf1 = 0
        self.igf1_height_mod = 0
        self.igf1_hair_mod = 0
        self.mc1r_mod = 0
        self.kitlg_mod = 0
        self.tyrp1_mod = 0
        self.tyr_variant = ""
        #Weight
        self.birth_weight = 0
        self.igf2_mod = 0
        self.igf2_height_mod = 0
        self.igf2_bool = False
        self.h19_active = False
        self.lep_factor = 0
        self.adcy5_score = 0

        #Sex
        self.sex_count = 0
        self.sex_genes = {}
        self.sex_list = ""
        self.sry_bool = False
        self.sry_active_val = 0

        self.sex_m_f_i = ""
        self.sex_set = ""
        self.sex_bool = False
        self.idx_dict = {}

        #Export Variables
        self.oca2_geno = ""
        self.herc2_geno = ""
        self.asip_geno = ""
        self.mc1r_geno = ""
        self.kitlg_geno = ""
        self.tyrp1_geno = ""
        self.IGF1_geno = ""
        self.igf2_geno = ""
        self.h19_geno = ""
        self.gdf5_geno = ""
        self.socs2_geno = ""


        self.export_dict = {
            "Cog_Vars": {
                "NOTCH2CU": []
            }
        }

        self.gamete_one = gamete_one
        self.gamete_two = gamete_two
    def get_gene(self, dict, lvl1):
        return dict[lvl1]


    # The role of genotyper is literal in the naming- it returns a genotype for a given gene based on the Geno entries found within the corresponding entry within geno_map.
    # The Geno entries are numeric values which are used as the weights for choosing the genotype. This allows for dynamic weighting for individual genes.
    def genotyper(self, lvl1,lvl2,gene):
        if lvl1 == NULL:
            raise ValueError("genotyper error")
        if lvl2:
            a, b, c = geno_map.get(lvl1,lvl2,gene, {}).get("Geno", (0, 0, 0))
        else:
            a, b, c = geno_map.get(lvl1, gene, {}).get("Geno", (0, 0, 0))
        self.genotype = random.choices(['AA', 'Aa', 'aa'], weights=[a, b, c])[0]
        match self.genotype:
            case "AA":
                return "AA"
            case "Aa":
                return "Aa"
            case "aa":
                return "aa"

    def router(self):
        match self.pheno_attribute:
            case "CU_Capacity":
                gene_return = get_gene(self.pheno_attribute, "CU_Capacity")
                genotype = genotyper(gene_return)
                notch_factor = self.notch2cu(genotype)
                self.export_dict["Cog_Vars"]["NOTCH2CU"].extend(notch_factor)
            case "eye_color":
                self.eyes()
            case "hair_color":
                self.hair()
            case "height":
                self.heighter()
            case "sex":
                self.xy(0,self.sex_set)

            case "birth_weight":
                self.birth_weight_check()
            case _:
                print("Checker match case error: Invalid gene name")


    def notch2cu(self, genotype):
        # formula is A=P(1+r)^t,
        # P = base rate
        # r = secondary_rate
        # t = step_rate

        # formula for step rate is

        # g = min + (max - min)4p(1-p)}

        # Development will come as a live value eventually, but I have yet to
        # build the logic for it so this is a temporary stand in

        development_rate = 1
        inital_step = 2


        base_rate = 0.25
        match genotype:
            case "AA":
                step_max_val = 3.58496
            case "Aa" | "aA":
                step_max_val = 3
            case "aa":
                step_max_val = 2
            case _:
                raise ValueError("notch error")
        step_max_rate = self.mcuph1()
        step_min_rate = self.bdnff(step_max_rate)
        secondary_rate = self.srgap2c()
        # Normalize developmental progress
        p = (development - initial_step) / (
                step_ceiling - initial_step
        )
        # Calculate current developmental growth rate
        growth_rate = g_min + (g_max - g_min) * 4 * p * (1 - p)
        # Advance development without exceeding ceiling
        development = min(
            step_ceiling, development + growth_rate
        )
        # Convert development to a whole step
        step_rate = int(development)
        notch_factor = base_rate * (1 + secondary_rate)**step_rate
        return notch_factor

    def srgap2c(self):
        # formula for calculating secondary rate is r=0.2n_A+0.8
        # n_A is the number of capital A's
        # grab genotype
        genotype = self.genotyper("Cog_Genes", "Network_Parameters", "SRGAP2C")
        if genotype not in ("AA", "Aa", "aA", "aa"):
            raise ValueError("srgap2c error")
        n_A = genotype.count("A")
        secondary_rate = (0.2 * n_A) + 0.8
        return secondary_rate

    def mcuph1(self):
        # This will handle max growth rate
        # Maths-
        # max = 0.2n_A+0.2
        genotype = self.genotyper("Cog_Genes", "Network_Parameters", "MCUPH1C")
        n_A = genotype.count("A")
        max = (0.2 * n_A) + 0.2
        return max

    def bdnff(self, max):
        # Maths-
        # q=0.05n_A+0.15
        # min = max * q
        # This will handle minimum growth rate calc
        genotype = self.genotyper("Cog_Genes", "Network_Parameters", "BDNFF")
        n_A = genotype.count("A")
        q = (0.05 * n_A) + 0.15
        min = max * q
        return min






    def imprintng(self):

        # This is a very basic stand in compared to what it will really
        # need to be designed to hold the place of something to yet
        # be fully designed so that I can fully design other things first.
        # Imprinting is not random, it is genetic.

        val_one = random.randint(0,1)
        if val_one == 1:
            return "Maternal"
        else:
            return "Paternal"

    def variator(self, gene):
        # We should research if individualized variation weights would work here
        variations = geno_map.get(gene, {}).get("Variations", "")
        chosen_variation = random.choice(variations)
        return chosen_variation


#Birth Weight needs finished

    def birth_weight_check(self):
        match self.gene:
            case "IGF1" | "H19":
                self.imprint_bool = self.imprinter("Imprint")
                if self.imprint_bool == True:
                    self.igf2_h19()
            case "adcy5":
                self.adcy5_factor = self.genotype_val_nums("Birth Weight")
            case "LEP":
                self.lep_factor = self.genotype_val_nums("Fetal Energy Signaling")
            case "SOCS2":
                self.socs2_factor = self.genotype_val_nums("HGH")
        if self.h19_active and self.igf2_mod > 0:
            self.igf2_mod *= self.h19_mod

#SRY is normally located on Y Chromosome. Translocation to X can cause masc intersexuality in an XX person
    def trans(self):
        self.translocate_bool = False
        self.trans_nums = [0, 1]
        self.translocate_num = random.choices(self.trans_nums, weights={1.15, 0.01})[0]
        if self.translocate_num == 1:
            self.translocate_bool = True
        else:
            self.translocate_bool = False

    def sex(self):
        def x(self):
            x = 1+1

        self.trans()
        #self.sry()
        self.x()
        self.y()

    def x(self):
        if self.translocate == True:
            self.sry(0.0)
            self.sex_m_f_i = "I"
        a, b, c = geno_map.get(self.gene, {}).get("Quantity", (0, 0, 0, 0, 0, 0))
        self.quantity_count = random.choices(a, b, c, weights={0.30, 5, 0.30, 0.15, 0.15, 0.15})
        for each in self.quantity_count:
            self.sex_set += "X"


    def x_y(self):

        def x(self):
            # This is where gene logic for SRY, SOX9, FGF9, and SF1 needs to go
            self.sry()
            self.sox9()
            self.fgf9()
            self.sf1()
            pass
        def y(self):
            # This is where gene logic for DAx1, WNT4, and RSP01 needs to go
            self.dax1()
            self.wnt4()
            self.rsp01()

            pass
        x()
        y()

    def xy(self, sry_weight_parameter, set):
        # We will need to abstract inheritence for now, but in the future SRY is inherited paternally
        self.weight_parameter = sry_weight_parameter

        self.sry_mut = False
        self.genotype_val_nums("mono_variants")
        a, b = geno_map.get(self.gene, {}).get("SRY Active", (0, 0))
        srys = [a, b]
        self.sry_active_val = random.choices(srys, weights={2, self.weight_parameter})[0]
        if self.sry_active_val == 1:
            self.sry_bool = True
        else:
            self.sry_bool = False

        self.sry_vars = self.genotype_val_nums("mono_variants")
        if self.sry_active_val == 0:
            self.sry_mut = False
        if self.sry_active_val == 1:
            self.sry_mut = True
        if self.sry_active_val == 2:
            self.sry_bool = False



        self.quantity_count = 0
        self.translocate = False
        self.trans_nums = [0, 1]
        self.translocate_num = random.choices(self.trans_nums, weights={1.15, 0.01})[0]
        if self.translocate_num == 1:
            self.translocate = True
        else:
            self.translocate = False

        match self.gene:
            case "X":
                if self.translocate == True:
                    self.sry(0.0)
                    self.sex_m_f_i = "I"
                a, b, c = geno_map.get(self.gene, {}).get("Quantity", (0, 0, 0, 0, 0, 0))
                self.quantity_count = random.choices(a, b, c, weights={0.30, 5, 0.30, 0.15, 0.15, 0.15})
                for each in self.quantity_count:
                    self.sex_set += "X"
            case "Y":
                if self.translocate == False:
                    self.sry(0.0)
                if self.sry_mut == True:
                    self.sex_m_f_i = "I"
                a, b = geno_map.get(self.gene, {}).get("Quantity", (0, 0))
                self.quantity_count = random.choice(a, b)
                if self.quantity_count == 0 | self.sry_bool == True:
                    self.sex_m_f_i = "I"
                else:
                    for each in self.quantity_count:
                        self.sex_set += "Y"
        self.set = set
        if self.sry_bool:
            set += "Y"

            self.sex_m_f_i = "m"
        else:
            set += "Y"
            self.sex_m_f_i = "f"


        self.sex_set = self.set


        match self.sex_set:
            case "XX" | "XXX" | "XXXX" | "XXXXX":
                self.sex_m_f_i = "F"
            case "XY" | "XXY":
                self.sex_m_f_i = "M"
            case _:
                raise ValueError("xy match error")
        self.export_dict["sex"] = self.sex_m_f_i









# I think what I was going for was having the weights fed in so that likelihood of a given variation can be dynamic.
# I think this is still a good idea, although we may reconsider later and find it unnessecary.

# Gene_variation is going to be a 'for now' scenario for a bit as different logic will need to be for static birth
# vs Inheritence and static birth is being built first
# Super temporarily within static birth we can just use randos


    # Added
    def gene_variation_assigner(self, gene):
        rando_one = random.randint(0, 1)
        if rando_one == 1:
            self.variation_bool = True

    # Added
    def gene_variation(self):
        if self.variation_bool == True:
            # We need to add a dictionary entry with the method that needs ran based on self.gene to do individual variation logic.
            self.method = geno_map.get(self.gene, {}).get("Method", "")
            match self.method:
                case "tyr":
                    self.tyr()




    # We need to make the var relevant in further gene values next
    def genotype_val_nums(self, parameter, gene):
        self.parameter_one = parameter
        a,b,c = geno_map.get(gene, {}).get(self.parameter_one, (0,0,0))
        match gene:
                case "aa":
                    return a
                case "Aa":
                    return b
                case "AA":
                    return c


    def genotype_val_nums_interface(self, gene, parameter):
        geno_1 = self.genotyper(gene)
        select = self.genotype_val_nums(parameter, geno_1)
        return select



    def sry(self):
        # We for now are using default weights in if_active but need to research the proper likelihoods and
        # weight them accordingly
        active_grab = geno_map.get("SRY", {}).get("SRY Active", (0, 0))
        if_active = random.choices(active_grab, weights={0.15, 0.01})[0]
        geno = self.genotyper("SRY")
        # Genotype val nums needs a parameter- the dict entry which is being fetched based on genotype- returns and thus
        # needs to be saved.
        self.sry_mod = self.genotype_val_nums_interface("SRY", "Geno")
        match if_active:
            case 0:
                self.sry_bool = False
            case 1:
                self.sry_bool = True
        self.sf1_active = True

    def sox9(self):
        while self.sox9_active:
            # This sets our inhibitor baseline value based on genotype
            base_dax1_inhibit = 0.0
            #geno = self.genotyper("SOX9")
            var1 = self.genotype_val_nums_interface("SOX9", "Geno")
            base_dax1_inhibit += var1
            match self.sry_bool:
                case "True":
                    # Upexpression
                    base_dax1_inhibit += self.sry_mod
                case "False":
                    # Non-SRY assisted logic
                    base_dax1_inhibit = base_dax1_inhibit
                    # This is the logic for activating FGF9 and SF1
            self.fgf9_active = True
            #self.sf1_active = True


    def sf1(self):
        if self.sf1_active == True:
            # This is where the logic for the gene will live
            self.sox9_active = True
        else:
            self.sox9_active = False
    def fgf9(self):
        if self.fgf9_active == True:
            # This is where the logic for the gene will live
    def DAX1(self):
        # Represses SF1, supports WNT4, RSPO1, FOXL2




    def tyr(self):
        variation = self.variator("TYR")
        geno = self.genotyper("TYR")
        #self.genotype_val_nums("PLACEHOLDER PARAMETER WILL NOT RUN", geno)
        self.genotype_val_nums_interface("TYR",)

        match variation:
            case "OCA1A":
                # A complete lack of melanin
                self.OCA1A_bool = True
            case "OCA1B":
                # A partial loss of melanin
            case "Reduction":
                # Slightly lowered skin pigment
            case "Gain":
                # Rasies melanin, extremely rare

                # In eyes OCA2 needs to be generated first, so we should ensure that is so, update the logic to check, and also update the logic
                # in accordance with structural changes from traitr


    def oca2(self):
        varitaion = self.variator("OCA2A")
        self.oca2_geno = self.genotyper("OCA2")
        self.genotype_val_nums("PLACEHOLDER PARAMETER WILL NOT RUN", geno)
        # this sets the top of the melanin potential
        tops = geno_map.get("OCA2", {}).get("Melanin Top", ())
        #We should add weights to this eventually.
        self.melanin_top = random.choices(tops, k=1)[0]
        if self.OCA1A_bool == True:
            self.melanin_top = 0
        # The completed genes line is probably unneeded but I want to double check first
        completed_genes["OCA2"] = "completed"
        self.export_dict["OCA2"] = self.oca2_geno


    def herc2(self):
        variation = self.variator("HERC2")
        self.herc2_geno = self.genotyper("HERC2")
        self.genotype_val_nums("PLACEHOLDER PARAMETER WILL NOT RUN", geno)
         # This is actual melanin production
        melanins = geno_map.get("HERC2", {}).get("Melanin", ())
         #This also needs weighted
        self.herc2_mod = random.choices(melanins, k=1)[0]
        if self.OCA1A_bool == True:
            self.herc2_mod = 0
        # The completed genes line is probably unneeded but I want to double check first
        completed_genes["HERC2"] = "completed"
        self.export_dict["HERC2"] = self.herc2_geno


    def asip(self):
        variation = self.variator("ASIP")
        self.asip_geno = self.genotyper("ASIP")
        self.genotype_val_nums("PLACEHOLDER PARAMETER WILL NOT RUN", geno)
        # Drives the hair towards more midrange/red values/colors
        self.melanin_range_half = self.melanin_top / 2
        if self.melanin_score >= self.melanin_range_half:
            self.asip_diff = self.melanin_score = self.melanin_range_half
            self.asip_diff *= .50
            self.asip_score = self.asip_score - self.asip_diff
        elif self.melanin_score <= self.melanin_range_half:
            self.asip_score = self.melanin_range_half
            self.asip_diff = self.melanin_range_half - self.melanin_score
            self.asip_diff *= 0.50
            self.asip_score = self.asip_score + self.asip_diff

        self.export_dict["ASIP"] = self.asip_geno
        return self.asip_score #self.asip_geno


    def mc1r(self):
        variation = self.variator("MC1R")
        self.mc1r_geno = self.genotyper("MC1R")
        self.genotype_val_nums("PLACEHOLDER PARAMETER WILL NOT RUN", geno)
        # MC1R interacts with ASIP to make either red or strawberry blonde- the more of an influence ASIP has, the more red the hair should be
        self.mc1r_mod = self.genotype_val_nums("Hair")
        self.export_dict["MC1R"] = self.mc1r_geno

        self.asip_score_two = self.asip_score * self.mc1r_mod

    def kitlg(self):
        variation = self.variator("KTLG")
        self.kitlg_geno = self.genotyper("KITLG")
        self.genotype_val_nums("PLACEHOLDER PARAMETER WILL NOT RUN", geno)
        # Darkens in proportion to expression
        self.kitlg_mod = self.genotype_val_nums("Hair")
        self.export_dict["KITLG"] = self.kitlg_geno
    def tyrp1(self):
        variation = self.variator("TYRP1")
        self.tyrp1_geno = self.genotyper("TYRP1")
        self.genotype_val_nums("PLACEHOLDER PARAMETER WILL NOT RUN", geno)
        # TYRP1 should increase melanin based on dominance
        self.tyrp1_mod = self.genotype_val_nums("Hair")
        self.export_dict["TYRP1"] = self.tyrp1_geno
    def IGF1(self):
        ticker = 0
        if_imprint = self.imprintng()
        # We need to double check if this gene should be Paternally or Maternally imprinted
        match if_imprint:
            case "Paternal":
                variation = self.variator("IGF1")
                self.IGF1_geno = self.genotyper("IGF1")
                self.genotype_val_nums("PLACEHOLDER PARAMETER WILL NOT RUN", geno)
                self.igf1_height_mod = self.genotype_val_nums("Height")
                self.igf1_hair_mod = self.genotype_val_nums("Hair")
                self.export_dict["IGF1"] = self.igf1_height_mod
            case "Maternal":
                ticker = 1

            case _:
                print("Imprint Error, call Stevie immediately.")

    def igf2(self):
        self.igf_ii = 0
        if_imprint = self.imprintng()
        match if_imprint:
            case "Paternal":
                variation = self.variator("IGF2")
                self.igf2_geno = self.genotyper("IGF2")
                self.genotype_val_nums("PLACEHOLDER PARAMETER WILL NOT RUN", geno)
                self.igf2_mod = self.genotype_val_nums("Birth Weight")
                self.igf2_height_mod = self.genotype_val_nums("Height")
                match self.igf2_geno:
                    case "AA":
                        igf_ii += 3.0
                    case "Aa":
                        igf_ii += 2.5
                    case "aa":
                        igf_ii += 1.0
                    case _:
                        print("igf2_match error")



            # We should review the amounts we're setting for maternal imprinting at some point
            case "Maternal":
                self.igf2_mod = 0
                self.igf2_height_mod = 0
            case _:
                print("IGF2 Imprint Error, call Stevie immediately.")
        self.export_dict["IGF2"] = self.igf2_geno
        def igf2r(self):
            # IGF2r is active regardless of IGF1's imprint status. It's job is to bind to IGF2 and get rid of the excess
            # in order to control growth. This implies that IGf2 will need both a threshold number and a dynamic actual amount,
            # both genetically determined.

            # If self.variatior doesn't have weighted choosing (I can't remember off of the top of my head) then
            # we need to add it specifically for this use case if for no other reason as the deletion varition needs to be
            # quite unlikely
            igf_iir = self.igf_ii
            variation = self.variator("IGF2R")
            match variation:
                case "c.500":
                    # Logic
                case "c.900":
                    # Logic
                case "Intron Variants":
                    # Logic
                case "Deletion":
                    # Logic
                case _:
                    print("IGF2R Error, call Stevie immediately.")
    def h19(self):
        variation = self.variator("H19")
        self.h19_active = True
        self.h19_geno = self.genotyper("H19")
        #I don't think birth weight is correct for the rewrite
        self.h19_mod = self.genotype_val_nums("Birth Weight")
        self.export_dict["H19"] = self.h19_geno
    def gdf5(self):
        variation = self.variator("GDF5")
        self.gdf5_geno = self.genotyper("GDF5")
        self.gdf5_mod = self.genotype_val_nums("Height")
        self.export_dict["GDF5"] = self.gdf5_geno
    def socs2(self):
        variation = self.variator("SOCS2")
        self.socs2_geno = self.genotyper("SOCS2")
        self.socs2_mod = self.genotype_val_nums("Height")
        self.export_dict["SOCS2"] = self.socs2_geno


    def melanin_ranger(self):

        self.melanin_range = range(self.herc2_mod, self.melanin_top)
        return self.melanin_range

    def hair(self):



            # All hail the new logic!
        self.IGF1()
        self.asip()
        self.mc1r()
        self.kitlg()
        self.tyrp1()
        self.asip_avg = self.asip_score
        self.mc1r_avg = self.asip_score_two
        self.kitlg_avg = self.kitlg_mod
        self.tyrp1_avg = self.tyrp1_mod
        self.hairlist = [self.asip_avg, self.mc1r_avg, self.kitlg_avg, self.tyrp1_avg]
        self.hair_melanin_score = statistics.mean(self.hairlist)




    def eyes(self):
        self.oca2()
        self.herc2()
        self.eye_melanin_value = self.melanin_top * self.herc2_mod

        self.eye_color = melanin_dict.get(self.eye_melanin_value, "Hair Color")
        self.export_dict["Eye color: "] = {self.eye_color}
        #return self.eye_color


    def birth_weight(self):
        #ADYC and IGF2 are going to go into birth weight, as will I think a factor based on HGH production
        self.birth_weight = statistics.mean(self.igf2_mod, self.adcy5_factor, self.lep_factor, self.socs2_factor)


    def shox(self):
        variations = self.variator("SHOX")

        match variations:
            case "Heterozygous Mutation":
                self.shox_disorder = "Léri-Weill Dyschondrosteosis"
                self.shox_mod = 0.15
            case "Homozygous Mutation":
                self.shox_disorder = "Langer Mesomelic Dysplasia"
                self.shox_mod = 0.75
            case "ISS":
                self.shox_disorder = "ISS"
                self.shox_mod = 0.20
            case "Normal":
                self.shox_mod = self.genotype_val_nums_interface("SHOX", "Height")

        return self.shox_mod

    def fgfr3(self):
        fgfr3_variation = self.variator("fgfr3")
        # From here we will need to hard code specific variation logic

        # These if statements will need to return a value
        if fgfr3_variation == "Variant":
            self.dwarfism_bool = True
            fgfr3_mod = 0
        else:
            self.dwarfism_bool = False
            fgfr3_mod = self.genotype_val_nums("Height", "FGFR3")

        return fgfr3_mod

    def heighter(self):
        #This is where we will run the imprint check
        heighter_genes = ["igf1","igf2", "h19", "gdf5", "socs2", "fgfr3","shox"]
        for gene in heighter_genes:
            if gene in self.imprints:
                #Run imprinting logic
                self.imprintng()
                # What happens next needs to go within the gene methods.
                # If the imprinted gene is not imprinted then we should just
                # Zero out the results so it has nothing to add into the
                # Final average

        self.IGF1()
        self.igf2()
        self.h19()
        # shox added
        fgfr3 = self.fgfr3()
        shox_mod = self.shox()

        if self.dwarfism_bool:
            self.height_factors = [x,igf1_mod,igf2_mod,gdf5_mod,socs2_mod]
            self.height = statistics.mean(self.height_factors)
            self.height *= shox_mod
            self.height *= self.dwarfism_mod
        else:
            self.height_factors = [x,igf1_mod,igf2_mod,gdf5_mod, socs2_mod, fgfr3]
            self.height = statistics.mean(self.height_factors)
            self.height *= shox_mod






# We need to make sure that we reallt need these three methods

    def geno_invert(self):
        self.idx_dict = {v["Idx"]: {"gene":k,**v} for k, v in geno_map.items()}
    def idx_fetch(self, idx):
        self.search_idx = idx
        return self.idx_dict[self.search_idx]

    def allele_runner(self):
        self.geno_invert()
        self.gene_assigner()
        self.dominance = self.genotyper()
        self.checker()
#OCA2- overall production, HERC2 actual production
#The hair melanin range runs 1.00-6.99


#Really gene() is only needed in abstraction. In inheritence genes will come from parents and go through a inheritence logic

class Gene:
    def __init__(self):
        #In inheritence we will need two alleles per gene, but for abstraction we may not use two.
        self.alleleOne = Allele().allele_runner()
        self.alleleTwo = Allele().allele_runner()
        self.geno = None

        while True:
            if self.alleleOne == self.alleleTwo:
                match self.alleleOne.Allele.self.genotype | self.alleleTwo.Allele.self.genotype:
                    case "AA":
                        self.geno = "AA"
                    case "Aa":
                        self.geno = "Aa"
                    case "aa":
                        self.geno = "aa"


                return False
            else:
                return True




    def determine_expression(self):
        if "dominant" in [self.alleleOne.dominance, self.alleleTwo.dominance]:
            return "dominant trait expressed"
        else:
            return "recessive trait expressed"

class Chromosome:
    def __init__(self):
        self.maternal_gene = Gene()
        self.paternal_gene = Gene()


class Genome:
    def __init__(self):
        #self.allele = Allele()
        #General
        self.genes = [geno_map]
        #Sex
        self.sex_genes_string = None

        self.sex_bool_genome = False
        #Disorders
        self.disorder = ""
        self.disorder_bool = False
        self.disorder_height_mod = 0
        self.disorder_CU_mod = 0
        self.diagnosis = ""

        #Attributes
        self.height = ""
        self.sex = ""
        #self.hair_avg = self.hair_avg()
        #self.hair_color = Phenotype().next.hair_color_picker()
        self.skin_color = ""

        self.sex_m_f_i = ""


        #self.alleles = {allele.name: allele for allele in alleles}
        #Genes
        #Some genes are relevant in multiple attributes; we need to account for this somehow but I'm tired.
        # A simple, immediate plan is to organize the match in checker via checker down to the gene then run any logic associated
        # with said gene for phenotype to build on. A simple answer to the multiple attributes situation is keep a list of
        # poly-attribute genes, check the current against it, and if it matches, run all logic for all attributes in one call
        # We will need to keep a list of completed poly-attribute genes as well to prevent double rolling. Or we can come up with something better after some sleep.
        self.eye_color = Allele("OCA2", "HERC2", pheno_attribute="eye_color")
        #self.HERC2 = Allele("HERC2", pheno_attribute="eye_color")
        self.SRY = Allele("SRY", pheno_attribute="sex")
        self.KITLG = Allele("KITLG", pheno_attribute="hair_color")
        self.TYRP1 = Allele("TYRP1")
        self.IGF1 = Allele("IGF1", pheno_attribute="height")
        self.IGF2 = Allele("IGF2", pheno_attribute="height")
        self.MC1R = Allele("MC1R", pheno_attribute="hair_color")
        self.TYR = Allele("TYR", pheno_attribute="hair_color")
        self.ASIP = Allele("ASIP", pheno_attribute="hair_color")
        self.SHOX = Allele("SHOX", pheno_attribute="height")
        self.GDF5 = Allele("GDF5", pheno_attribute="height")
        self.SOCS2 = Allele("SOCS2", pheno_attribute="birth_weight")
        self.ADYP = Allele("ADYP", pheno_attribute="birth_weight")
        self.LEP = Allele("LEP", pheno_attribute="birth_weight")
        self.H19 = Allele("H19", pheno_attribute="birth_weight")
        self.X = Allele("X", pheno_attribute="sex")
        self.Y = Allele("Y", pheno_attribute="sex")






    def get(self, gene):
        return self.alleles[gene]
    #def something(self):

    def pair(self):
        self.chromo_one = Chromosome()
        self.chromo_two = Chromosome()
        return (self.chromo_one, self.chromo_two)

    def genome_builder(self):

        self.pair_count = 0
        while self.pair_count < 23:
            completed_genes.append(self.pair())
            self.pair_count += 1







    def disorderer(self):
        if self.sex_genes_string in sex_chromsome_conditions:
            self.disorder_bool = True
            self.disorder = sex_chromsome_conditions.get(self.pair(), {}).get("Condition", "")
        elif self.sex_genes_string != sex_chromsome_conditions:
            self.disorder_bool = False
        match self.disorder_bool:
            case "True":
                self.diagnosis = disorders.get(self.disorder, {})
                if "Height Mod" in self.diagnosis:
                    self.disorder_height_mod = [self.diagnosis["Height Mod", (0,0,0)]]
                    self.disorder_height_mod = random.choice(self.disorder_height_mod)
                if "CU Mod" in self.diagnosis:
                    self.disorder_cu_mod = [self.diagnosis["CU Mod", (0,0,0)]]
                    self.disorder_cu_mod = random.choice(self.disorder_cu_mod)
            case "False":
                pass



#Let's try to generate a sex in test_brain.py!
#Phenotype is where we will finalize some dynamic vals, but not all
class Phenotype(Genome):
    trait_map = {
        "eye_color": {"Genes": ["OCA2", "HERC2"], "Methods": "eye_melanin_val_gen"},
        "hair_color": {"Genes": ["MC1R", "TYR", "ASIP", "KITLG"], "Methods": "hair_melanin_val_gen"},
        "height": {"Gene": ["SHOX", "IGF1", "IGF2", "GDF5", "SOCS2"], "Methods": "heighter" },
        "birth_weight": {"Genes": ["ADYP", "LEP", "SOCS2", "IGF1", "H19"], "Methods": "birth_weight_checker"},
        "sex": {"Genes": ["X", "Y"], "Methods": ["xy"]}
    }
    pheno_order = {"hair_color", }


    def eye_colorer(self):
        self.eye_color = Allele().eye_color


    def generate(self, *args, trait_name):
        for i, item in enumerate(args, start=1):
            genes_list = list(args)



        self.trait_name = trait_name
        #allele = Allele(self.gene_name, self.trait_name)
        self.trait_info = self.trait_map[self.trait_name]
        self.relevant_genes = self.trait_info["Genes"]
        for gene in self.relevant_genes:
            A
        self.method_name = self.trait_info["Methods"][0]
        self.method = getattr(self, self.method_name)


    def traitr(self,trait_name):



        self.trait_info = {self.trait_map[trait_name]}
        self.relevant_genes = [self.trait_info["Genes"]]
        for gene in self.relevant_genes:
            Allele(gene, trait_name)
            #From here within allele we will need to run all values associated with a given gene from a single call

        self.method_name = self.trait_info["Methods"][0]
        self.method = getattr(self, self.method_name)
        # return self.method(self.relevant_genes)
    def traitrr(traitr):
        t = traitr
        for g in t.relevant_genes:
            Allele(g)
        completed_genes.append(t)
    def eye_color_debug(self):

        self.eye_color = self.traitr("eye_color")

# We need to figure out what we plan to do about going from calling Allele to assigning traits. For example, running traitr("eye_color") is going to run Allele for OCA2 and HERC2.
# Eye color needs both genes in order to be determined. This will need specific logic then, as will I think each trait. I'm sleepy though so I could be wrong.
    # We should ensure that each gene only generates once per agent. Genes that are common between traits should not be re rolled per trait.
    def assigner(self):






        def hair_avg(self):

            Allele.asip_avg = Allele.asip_score
            Allele.mc1r_avg = Allele.asip_score_two
            Allele.kitlg_avg = Allele.kitlg_mod
            Allele.tyrp1_avg = Allele.tyrp1_mod
            Allele.hairlist = [Allele.asip_avg, Allele.mc1r_avg, Allele.kitlg_avg, Allele.tyrp1_avg]
            Allele.melanin_score = statistics.mean(Allele.hairlist)

        def hair_color_picker(self):
            for color, data in hair_melanin_dict.items():
                start, end = data["Idx"]
            if start <= Allele.melanin_score <= end:
                return color
            return "Unknown"
    def eye(self):
        allele = Allele()
        Genome.eye_color = allele.eye_color



    def print(self):
        print(self.height)
        print(self.sex)
        print(self.eye_color)
        print(self.hair_color)

    def sex_debug(self):
        allele = Allele()
        #The current weight parameter in sry (0) is a placeholder, needs calculated
        Phenotype.sexer()sry(0)
        Phenotype.sexer().xy()
        Phenotype.sexer().if_sry(allele.sex_set)
        Phenotype.sexer().sex_assigner()
        print(self.sex_m_f_i)
class GameteInterface():
    def __init__(self, method,gamete_one, gamete_two):
        # The goal of the gamete interface is to create and export gametes for the zygote class to use.
        # The generation method is important in how this functions so it is fed in as an arg and immediately on init self.method is
        # assigned and method_match is ran so the the correct path forward can be followed.
        self.method = method
        self.method_match()
        allele = Allele()
        # These next three lines will likely need tweaked, they're just a rough outline of what I'm
        # trying to accomplish.

        self.gamete_one = [gamete_one]
        self.gamete_two = [gamete_two]
        self.gamete_one.get("Genotype",0)


        # We should initalize a loop that runs punnet for each gene with the genotype data coming from the gametes and
        # have the results saved to be exported as a genetic profile.
        for gene in geno_map:
            self.punnet(geno_map[gene])
    def method_match(self):
        match self.method:
            # This will be the differing logic for static and reproductive generation logic.
            # Both should aim to return either the two completed gamete profiles to be combined into
            # a singular profile after logic or two just return the finalized genome object.
            # From there it will be passed onto the Zygote stage.

            case "static":
                print("I only added this line to get rid of the stupid error without adding logic here yet.")
                # Static Generation will still end up calling punnet but instead of having imported parents genomes to work from,
                # the base parental genetic information will be randomly generated, or at least within certain healthy thresholds,
                # just in that we wouldn't want anything incapable of maintaining homeostasis to be generated.
            case "reproductive":
                self.punnet(self.gamete_one, self.gamete_two)
            case _:
                print("Method_Match Error")

    def punnet(self, gene):
        # If we are just feeding in the entire dict entry from geno_map as the arg when punnet is called then we can extract the gene name
        # from within the entry instead of needing it as an arg.
        # The genotypes from the gametes will still need to be fed in as args, at least from as far as I can tell at this moment.
        gene[] = gene



        match genotype_one, genotype_two:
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

        return export_genome


class ZygoteGenerator:
    def __init__(self,gamete_one,gamete_two):
        self.gamete_one = gamete_one
        self.gamete_two = gamete_two
class AlleleInterface:
    def __init__(self):
        self.alleles = {}
        # self.punnet_export_genome = {}
        self.pheno_export = {}
        #self.exported_genome = {}
        self.phenos = ["eye_color", "hair_color", "height", "birth_weight", "sex"]
        for pheno in self.phenos:
            self.alleles[pheno] = Allele(pheno)
            self.pheno_export = allele.export_dict[pheno]
            self.pheno_export[pheno] = self.export()
        return self.pheno_export





    def export(self):
        # This is where the export logic will actually need to go.
        # Export is called from within the init of AlleleInterface, which is called from ReproductionEngine.
        # Export will need to take all of the finalized values generated within Allele ready for export and hand them
        # off to ReproductionEngine so they can be passed into the punnet logic.
        self.punnet_export_genome = {
            "Sex": [allele.sex_m_f_i],
            "Genes": {"OCA2": allele.oca2_geno,
                      "HERC2": allele.herc2_geno,
                      "ASIP": allele.asip_geno,
                      "MC1R": allele.mc1r_geno,
                      "KITLG": allele.kitlg_geno,
                      "TYRP1": allele.tyrp1_geno,
                       "IGF1": allele.IGF1_geno,
                      "IGF2": allele.igf2_geno,
                      "H19": allele.h19_geno,
                      "GDF5": allele.gdf5_geno,
                      "SOCS2": allele.socs_geno}
        }
        return self.punnet_export_genome


if __name__ == "__main__":
    ZygoteGenerator()
    AlleleInterface()