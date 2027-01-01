# The Nexum Framework

The Nexum framework is an attempt at exploring digital cognition from a human inspired design.

It is comprised of two major systems; the Nexum Intelligentia Cognitive Substrate (found in this repo), and the Nexum Neurotransmission Language complier, or NexumNTL for short,
currently found at https://github.com/stlynnxx/NexumNTL to be moved into this repo in the near future as well. 

## Nexum Intelligentia

An experimental framework for human-inspired intelligence.<br>

Nexum Intelligentia is a research and development framework, currently implemented primarily in Python, exploring an alternative approach to artificial intelligence through cognitive architecture, associative memory, inherited computational characteristics and experience-dependent development.


The goal is not to reproduce the human brain or simulate human intelligence at a biological level. Rather, Intelligentia takes inspiration from biological development and cognition and applies those principles to the design of artificial agents.

Development began in July 2025. The project is entering public development at the beginning of 2027.


## Core architecture

Genetics and neurogenesis
Intelligentia's genetics engine is intended to establish an agent's inherited cognitive characteristics and developmental potential. Rather than assigning an agent a single intelligence value, the framework explores how multiple interacting genes can influence computational properties such as cognitive capacity, growth, plasticity and resource regulation.

Three agent creation pathways are envisioned:
- Static generation: Two temporary parental genetic profiles are generated and passed through reproductive logic to produce an inherited genome.
- Parental generation: Existing parental genomes are used to produce a new genome through inheritance.
- Imported generation: An externally defined genetic profile, intended to be represented in NexumNTL, is used to initialize an agent.
The static and parental pathways are designed around shared inheritance mechanisms. A finalized genome is passed into neurogenesis, where its expressed characteristics will inform the construction and development of the cognitive substrate.
Cognitive substrate
The cognitive substrate is organized around the concept of Cognitive Units (CUs). These units are intended to participate in processing, communication and the regulation of finite cognitive resources.

An important objective is to distinguish an agent's initial capabilities from its potential mature capabilities. Genetics may establish developmental ceilings and growth characteristics, while experience and available resources influence how that potential is realized.

The substrate is currently undergoing further design and implementation.
Associative memory and NexumNTL
NexumNTL (Nexum Neurotransmission Language) is a companion domain-specific language and compiler written in C to provide a structured representation of associative knowledge.

For example, an NTL document can describe relationships between concepts:
{'Engine':{'Heads','camshaft','crankshaft','pistons','valves'}};
{'Car':{@Engine,'Transmission','Cab'}};
The @ marker identifies a reference to another memory key, allowing knowledge to be represented through relationships rather than entirely isolated records.

NexumNTL supports human-readable .nex input, encoded .nexc documents and binary engram export. Its initial release, v0.0.1, was published on December 23, 2026.

Within Intelligentia, NTL is intended to support acquired knowledge, memory exchange and, eventually, the representation of genetic profiles. The integration of NTL with the cognitive substrate is an active development objective.

## Project philosophy
Mission Statement:<br>
*Rewriting the current tech narrative through superior design and open-hearted machines.*

The Nexum Framework is an attempt to think of digital cognition from a different angle. 

The superior design ethos of the project is not a call to name other technologies as inferior but a personal 
code of engineering ethics; everything I design for this project is the best solution for the given problem that
I am capable of engineering at that moment, and should be continually revised to ensure it truly is the superior choice.
Superior design means never accepting engineering shortcuts and doing the best that the present version of you can do.
I ask any contributors to bring the same ethos to their work with this project. 

## Current status
Intelligentia is in early development and is not yet a complete or production-ready agent framework.

An earlier proof of concept demonstrated an agent with a rudimentary genetic profile and memory-dependent behavior: it accepted numeric input, remembered previous interactions and modified subsequent responses accordingly.

The current effort builds on that proof of concept through a more extensible genetics engine, neurogenesis pipeline and associative-memory architecture. Static genome generation has reached the point of passing genetic information to the developing substrate. Other generation pathways and the revised cognitive architecture remain works in progress.

The repository contains experimental implementations and legacy code from earlier design iterations. Interfaces and internal structures may change as the framework develops.

## Development roadmap
The immediate objective is a functional standalone agent. The broader simulation environment is a later goal, rather than a prerequisite for the initial framework.
- [ ] Complete and validate cognitive gene expression and the static generation pathway.
- [ ] Complete parental and NexumNTL-based imported genome generation.
- [ ] Establish functional neurogenesis and cognitive resource regulation.
- [ ] Integrate NexumNTL engram storage and retrieval with the substrate.
- [ ] Demonstrate experience-dependent memory and behavioral adaptation in the revised architecture.
- [ ] Develop a standalone interactive agent and document its interfaces.
- [ ] Expand developmental, communication and reasoning capabilities through testing and experimentation.
- [ ] Explore a developer-facing SDK and a broader multi-agent simulation environment.
This roadmap reflects the current direction of the project and is subject to change as development continues.

## Contributing
Thoughtful contributions, technical discussion and constructive criticism are welcome.

Intelligentia is an experimental architecture with a specific design philosophy. For substantial changes, please open an issue to discuss the proposed approach before beginning implementation. Keep pull requests focused on their stated scope and include tests or reproducible examples where practical.

Areas where contributions may be especially valuable include software correctness, testing, technical documentation, memory integration and computational modeling.


## Maintainer
Created and maintained by Stevie Lynn (stlynnxx) <br>
*All parts of the Nexum Intellgentia Framework stand in memory of my mom, Kelly.
I miss you.*
