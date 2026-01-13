import random
import operator
import statistics
import GeneticsEngine




#Everything before now is for static generation. Inheritence will be abstracted and randomized for the purpose of simply spawning an agent.
#We will dive deeper into inheritence when these kinks are first worked out!
class Grandparent:
    #We need to initialize 23 chromosomes from each grandparent to go into each parent, and then 23 from each parent into current.
    def __init__(self):
        self.haploid = self.grand_haploid_genome()


    def grand_haploid_genome(self):
        chromo_count = 23

        return [Chromosome() for _ in range(chromo_count)]

#A grandparent set consists of two haploids - a grandparent set is equivalent to a parent
#All of this is written from the perspective of the self- the individual grandparent is only expressed as a haplod as that is all they are passing on the parent which gave birth to the self.


class Grandparents:
    def __init__(self, grandparent_set_one, grandparent_set_two):
        self.grandparent_set_one = self.grandparent_set()
        self.grandparent_set_two = self.grandparent_set()
    def grandparent_set(self):
        gp1 = Grandparent()
        gp2 = Grandparent()
        return [gp1,gp2]
#Since grandparent_sets are arrays, take the evens from one and the odds from the other and combine them to make parent

class Parent:
    def __init__(self, grandparent_set):
        self.haploid = self.parent_haploid_genome(grandparent_set)

    def parent_haploid_genome(self):
        gp1, gp2 = self.grandparent_set  # unpack the two grandparents
        hap1 = gp1.haploid
        hap2 = gp2.haploid
        return [random.choice(pair) for pair in zip(hap1, hap2)]

class Parents:
    def __init__(self):
        self.parents = self.parent_set()

    def parent_set(self):
        p1 = Parent()
        p2 = Parent()
        return [p1,p2]
class Self:
    def __init__ (self):
        self.genome = Parents()



allele_first = Allele()
allele_second = Allele()
result = Gene(allele_first, allele_second)
print(result)


