import sys,termios,tty
import statistics
from dataclasses import dataclass
import random
import math



response_bank_zero = {}
response_bank_one = {}

handoff = {"store": {"Value Amount": (), "Input Type": "", }}
@dataclass
class Node:
    base: float
    augment: float
    emit: float = 0.0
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


class FrontalLobe:
    def __init__(self):
        self.number = 0
        self.binary_idx = 0
        self.response_bank = 0
        self.input_type = handoff["store"]["Input Type"]

    def test_process_two(self):
        for


    def test_process(self):
        self.stimuli = handoff['store']
        match self.stimuli:
            # This isn't how you do case ranges, Stevie.
            case 0,1,2,3,4:

                self.binary_idx = 0
            case 5,6,7,8,9:
                self.binary_idx = 1
        if self.binary_idx == 0:
            self.response_bank = 0
        elif self.binary_idx == 1:
            self.response_bank = 1
        # From here we will need the logic that will dictate which response bank to use and then grab the genetic parameters in order
        # to choose a response from said bank



    def debug(self):
        print("Frontal Lobe side handoff: ", handoff['store'])
    def cu_engine(self):
        # Here we will need to build the neuromorphic-style CU clusters.
        # Each cluster should have an assigned task, with the baseline CU value being the equivalent to the bas voltage in a transistor.
        self.cu_baseline = "" # This will be pulled from reproduction, and be a finalized value which we haven't named yet. Something like cu_avg, likely. Or cu_final, etc.
    def minicolumn(self, node_size, column_size):
        # This will need to take the baseline value and augment it by the genetic value outputting the result.
        # The collective average of the CU's in a given cluster will be the overall output of the cluster.
        # The amount of CU's in a given cluster should be dynamic and adjusted accordingly alongside the baseline based on
        # probably the same or similar factors as the baseline adjustments as we've outlined in documentation already.
        # There should be a hard limit on possile CU's in a given cluster.
        # self.cu_baseline = cu_baseline
        # self.cu_augment = 0
        # self.cu_emit = self.cu_baseline * self.cu_augment
        # return self.cu_emit
        self.node_size = node_size
        self.column_size = column_size
        cu = CognitiveUnit(emit_entropy=0.0, augment=0.0, size=self.node_size)
        for i in range(column_size):
            cu.process(stimulus=random.random())








    def cluster_one(self):
        self.cu_one = self.minicolumn()
        self.cu_two = self.minicolumn()
        self.cu_three = self.minicolumn()
        self.cu_four = self.minicolumn()
        self.cu_five = self.minicolumn()
        self.cluster_average = statistics.mean([self.cu_one, self.cu_two, self.cu_three, self.cu_four, self.cu_five])


class Hippocampus:
    def __init__(self):

        self.encode()
        self.export()
        self.string_binary = ""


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
        front = FrontalLobe()
        while True:
            # self.read_key()
            #key = self.read_key()
            self.string_binary = ""
            user_input = input("Enter Something: ")
            #if key == "\x1b":
            #    break
            # self.read_key()
            # if user_input == "\x1b":
            # break
            input_type = type(user_input)
            handoff["store"]["Input Type"] = input_type
            input_size = sys.getsizeof(user_input)
            input_dividend = input_size / 512
            # Here we will need to either convert the string as a whole to ascii values, or do it letter by letter.
            # From there we can translate the ascii decimals into binary.
            string_decimal_list = [ord(char) for char in user_input]
            for idx, char in enumerate(string_decimal_list):
                handoff['store'][idx] = char

            front = FrontalLobe()
            front.debug()
            print(string_decimal_list)
            for num in string_decimal_list:
                self.string_binary += format(num, '08b') + " "
            print(input_type)
            print("Input Size: ", input_size, "bytes")
            print("Input Dividend: ", input_dividend)
            print("Input Dividend: ", input_dividend)
            print("Binary  Conversion: ", self.string_binary)
            handoff['store'] = string_decimal_list
            print("Handoff: ", handoff['store'])
            print(front.debug())




            #if key == "\x1b":
            #    break

    #def export(self):
     #   return self.string_binary


