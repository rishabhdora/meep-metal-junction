# FDTD Simulation of Light–Matter Interaction Using MEEP

This repository contains a python based FDTD simulation using MEEP to study the interaction of a Gaussian electromagnetic source with a bow-tie metallic junction inside a cubic simulation box with PML boundaries.

## Features

- 3D FDTD simulation using MEEP
- Gaussian source excitation
- Metallic junction geometry with Perfectly Matched Layers (PML)
- Field and transmission analysis

## Dependencies

- python3
- hdf5
- meep (<https://github.com/NanoComp/meep/>)

## Directory Structure

- src/ - python source code
- scripts/ - bash script
- plots/ - Simulation output plots

## Simulation Steps

- Simulation parameters, junction geometry, EM source etc. can be changed in src/simulation.py
- Resolution, junction width, frequency etc. can be changed in scripts/run.sh
- Run the simulation using scripts/run.sh
- Plot the electric field using src/plot.py
