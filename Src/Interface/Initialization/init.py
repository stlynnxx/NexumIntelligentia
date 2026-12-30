from Src.Substrate.Brain import Brain
import argparse


#argparse setup

args = parser.parse_args()
parser = argparse.ArgumentParser()
parser.add_argument("--generate", "-g",choices=["parental", "static", "imported"], default="static")
# This will handle spurring the process of creating a new agent

class Create():
    def __init__(self):
        self.Brain = Brain()
        self.Constructor = Constructor()
        if args.generate == "parental":
            origin_flag = 0
        elif args.generate == "static":
            origin_flag = 1
        elif args.generate == "imported":
            origin_flag = 2
        self.genome = Brain.neurogenesis(origin_flag)
        Constructor(self.genome)




