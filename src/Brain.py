import statistics
from getopt import error

import ReproductionEngine
import StaticGenerator
from dataclasses import dataclass
import math
import random
import sys, termios, tty



# We need to abstract dopamine
class Brain:
    def __init__(self):
        neurogenesis_flag = 0
        reproduction_flag = 0
        self.brain_init()
        neuro_ret = self.neurogenesis(neurogenesis_flag, reproduction_flag)
        if neuro_ret != 0:
            error("Neurogenesis error")
            exit(1)

    def brain_init(self):
        active_network = CognitiveNetwork()
        self.cerebrum = self.Cerebrum()
        self.frontal_lobe = self.Frontal_Lobe()
        self.parietal_lobe = self.Parietal_Lobe()
        self.temporal_lobe = self.Temporal_Lobe()
        self.occipital_lobe = self.Occipital_Lobe()
        self.cerebellum = self.Cerebellum()
        self.pons = self.Pons()
        self.midbrain = self.Midbrain()
        self.dopamine = self.Dopamine()
    def neurogenesis(self, neurogensis_flag, reproduction_flag):
        # This will receive the incoming genetic profile and use the parameters to spin up the neural net.
        # The genetic profile should by default in all agnets contain the various bitfield templates.
        match neurogensis_flag:
            case 0:
                # neurogenesis from generated genetic profile
                if (reproduction_flag == 0):
                    # genetic profile comes from reproductive process
                    # we need to import parental genomes to be passed to Reproduction
                    ReproductionEngine.BipotentialGonad
                    reproduction = ReproductionEngine.Reproduction(maternal_genome, paternal_genome)
                elif (reproduction_flag == 1):
                    # genetic profile is generated fresh

            case 1:
                # neurogenesis from imported genetic profile
                pass
            case _:
                pass



    def cerebrum(self):
        self.frontal_lobe = self.Frontal_Lobe()
        self.parietal_lobe = self.Parietal_Lobe()
        self.temporal_lobe = self.Temporal_Lobe()
        self.occipital_lobe = self.Occipital_Lobe()


@dataclass
class Node:
    base: float
    augment: float
    emit: float = 0.0


# CUs are being rewritten in C
class CognitiveUnit:
    def __init__(self, emit_entropy, augment, size=100):
        self.Nodes = []
        self.emit_entropy = emit_entropy
        for i in range(size):
            node = Node(
                # random.random is wrong
                base=random.random(),
                augment= augment,

            )
            self.Nodes.append(node)
    def process(self, stimulus: float) -> float:
        total_emit = 0
        for node in self.Nodes:
            node.emit = math.tanh((node.pre_base + stimulus) * node.augment)
        total_emit += node.emit
        total_emit *= node.emit_entropy
        return total_emit / len(self.Nodes)


class CognitiveNetwork:
    def __init__(self):
        # CognitiveUnit needs emit_entropy, augment and size fed in
        cu = CognitiveUnit(emit_entropy, augment, size=100)
        self.bank_one = self.bank()
        self.bank_two = self.bank()
        self.bank_three = self.bank()
    def network_interface(self, cog_tag, unit_size, cluster_size):
        self.cog_tag = cog_tag
        self.unit_size = unit_size
        self.cluster_size = cluster_size

    def bank(self):

         cluster_size = cluster_size
         unit_size = unit_size
         self.cluster(cluster_size)


    def cluster(self, cluster_size, unit_size):
        cluster_size = cluster_size
        CognitiveUnit(4, 5, size=unit_size)



# We're going to take the cog_tag factor at least out of the banks and clusters and build an interface to feed those in while the network
# idles in the background.
# Actually, make that all of the args, including cluster size and unit size. All of these factors will be fed in dynamically
# through the interface that we will build.

# If the input is handed to the Thalamus as the full sized 512 bit entry then within Thalamus it will need to be
# Taken apart and analyzed. How should we do this?
class Thalamus:
    def __init__(self, input):
        self.binary_input = input


class router:
    def __init__(self, input):
        input = input






class FrontalLobe:
        #Desicion making, planning, problem solving, personality, CUs



    def __init__(self):
        self.cu_baseline =  # This will be pulled from reproduction, and be a finalized value which we haven't named yet. Something like cu_avg, likely. Or cu_final, etc.


    def cu_engine(self):
        # Here we will need to build the neuromorphic-style CU clusters.
        # Each cluster should have an assigned task, with the baseline CU value being the equivalent to the bas voltage in a transistor.
        self.cu_baseline = # This will be pulled from reproduction, and be a finalized value which we haven't named yet. Something like cu_avg, likely. Or cu_final, etc.

    def cognitive_unit(self, cu_baseline):
        # This will need to take the baseline value and augment it by the genetic value outputting the result.
        # The collective average of the CU's in a given cluster will be the overall output of the cluster.
        # The amount of CU's in a given cluster should be dynamic and adjusted accordingly alongside the baseline based on
        # probably the same or similar factors as the baseline adjustments as we've outlined in documentation already.
        # There should be a hard limit on possile CU's in a given cluster.
        self.cu_baseline = cu_baseline
        self.cu_augment = 0
        self.cu_emit = self.cu_baseline * self.cu_augment
        return self.cu_emit



    def cluster_one(self):
        self.cu_one = self.cognitive_unit()
        self.cu_two = self.cognitive_unit()
        self.cu_three = self.cognitive_unit()
        self.cu_four = self.cognitive_unit()
        self.cu_five = self.cognitive_unit()
        self.cluster_average = statistics.mean([self.cu_one, self.cu_two, self.cu_three, self.cu_four, self.cu_five])




class Hippocampus:
    def __init__(self):
      self.encode()


    def read_key(self):
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            ch = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
            return ch
    def encode(self):
        while True:
            # self.read_key()
            key = self.read_key()
            string_binary = ""
            user_input = input("Enter Something: ")
            if key == "\x1b":
                break
            # self.read_key()
            # if user_input == "\x1b":
            # break
            input_type = type(user_input)
            input_size = sys.getsizeof(user_input)
            input_dividend = input_size / 512
            # Here we will need to either convert the string as a whole to ascii values, or do it letter by letter.
            # From there we can translate the ascii decimals into binary.
            string_ascii_list = [ord(char) for char in user_input]
            print(string_ascii_list)
            for num in string_ascii_list:
                string_binary += format(num, '08b') + " "
            print(input_type)
            print("Input Size: ", input_size, "bytes")
            print("Input Dividend: ", input_dividend)
            print("Input Dividend: ", input_dividend)
            print("Binary  Conversion: ", string_binary)
            print("Press ESC to exit, enter to proceed.")




class Parietal_Lobe:
            #Mostly Sensory Information
 class Temporal_Lobe:
            #Auditory comprhension, language, memory
class Occipital_Lobe:
class Cerebellum:
    def __init__(self):
class Pons:
    def __init__(self):
class Midbrain:
    def __init__(self):
        #This is where we will abstract neurotransmitters
    def Dopamine(self, units):
        #This will update overall dopamine based on units. Dopamine should be called appropriately. Dopamine will be
        #a dynamic factor in CU's
        self.units = units


class BrainStem:
    def __init__(self):

