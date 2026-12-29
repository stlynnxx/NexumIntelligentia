import Brain
import argparse


#argparse setup
parser = argparse.ArgumentParser()
parser.add_argument("--genome", "-g",choices=["parental", "static", "imported"], default="static")
# This will handle spurring the process of creating a new agent

class Create():
    def __init__(self):
        if args.genome == "parental":
            origin_flag = 0
        elif args.genome == "static":
            origin_flag = 1
        elif args.genome == "imported":
            origin_flag = 2
        Brain.Brain().neurogenesis(origin_flag)

