import meep as mp
import argparse
from meep.materials import Au


# === Simulation parameters ===
## DEFINE SIMULATION CELL SIZE in μm, 1 MEEP unit = 1 μm

padding = 1.5    # PML thickness (Should be greater than 1.5 times the wavelength for convergence)
length_z = 3.0   # physical domain size (μm)    #propagation direction
length_x = 2.0
length_y = 2.0

## General variables (defined in SBATCH file later to run ) 

parser = argparse.ArgumentParser(description='Run Meep simulation with varying PML thickness and resolution.')
parser.add_argument('--resolution', type=int, default=40, help='Resolution of the simulation')
parser.add_argument('--w', type=float, default=1, help='Width of the junction')
parser.add_argument('--fcen', type=float, default=0.76, help='1/frequency')
parser.add_argument('--S', type=float, default=0.5, help='Courant_factor')
parser.add_argument('--A', type=float, default=0.16, help='Source_width')
args = parser.parse_args()
 
resolution = args.resolution
w=args.w
fcen=args.fcen
S=args.S
A=args.A


# === Parameters for JUNCTION GEOMETRY ===
## For_Bow_tie_junctions 

half_gap = w / 2.0
total_x = length_x + 2 * padding
total_y = length_y + 2 * padding
left_edge = -0.5 * total_y          # vertice of prism
right_edge = 0.5 * total_y          # vertice of prism
h = total_y                        # height of triangle (covers y-dimension fully)


# === Define triangle vertices ===
vertices_left = [
    mp.Vector3(-half_gap, 0.0, 0.0),              # Tip
    mp.Vector3(left_edge, -h / 2.0, 0.0),       # Base B
    mp.Vector3(left_edge,  h / 2.0, 0.0)        # Base C
]

vertices_right = [
    mp.Vector3(half_gap, 0.0, 0.0),               # Tip
    mp.Vector3(right_edge,  h / 2.0, 0.0),      # Base C
    mp.Vector3(right_edge, -h / 2.0, 0.0)       # Base B
]

# Prism height (z-direction thickness)
height_z = (length_z + 2*padding) / 2.0 

# Function to compute centroid of vertices for placement
def centroid(vertices):
    cx = sum(v.x for v in vertices) / len(vertices)
    cy = sum(v.y for v in vertices) / len(vertices)
    return mp.Vector3(cx, cy, height_z/2) # to fix the prism in lower half od the cell

center_left = centroid(vertices_left)
center_right = centroid(vertices_right)


# Create metallic prisms (can choose different materials from MEEP, eg. gold (Au))

prism_left = mp.Prism(vertices=vertices_left, height=height_z, center=center_left, material=mp.metal)
prism_right = mp.Prism(vertices=vertices_right, height=height_z, center=center_right, material=mp.metal)

geometry = [prism_left, prism_right]            # geometry goes in simulation function

## === JUNCTION ENDS ==== ###

## ===== Defining simulation cell with PML ===== ##

cell_size = mp.Vector3(length_x + 2*padding, length_y + 2*padding, length_z + 2*padding)

# Define PML boundary layers
pml_layers = [mp.PML(thickness=padding)]

## ==== SOURCE ===== ##
## ==== GAUSSIAN SOURCE (can use Plane wave continous soure defined in MEEP as well, func name = sources_pw)
## fwidth = temporal width of envelop, cutoff = cuts the wave oscillations 
 
sources_gaussian = [mp.Source(
    src=mp.GaussianSource(frequency=1/fcen, fwidth=A, cutoff=4),
    component=mp.Ex,
    center=mp.Vector3(0, 0, -length_z/2 + 0.5),
    size=mp.Vector3(length_x, length_y, 0),
    amplitude=1.0)]


## === SIMULATION (MEEP function)=== ## 

# Create simulation object
sim = mp.Simulation(
    cell_size=cell_size,
    geometry=geometry,
    sources=sources_gaussian,
    k_point=mp.Vector3(0,0,1).scale(1/fcen),
    boundary_layers=pml_layers,
    resolution=resolution ,
    force_complex_fields=True,
    Courant=S,
    filename_prefix = f'gaussian_bowtieMetal_Twidth_{A}_lambda_{fcen}_width_{w}_res{resolution}_S{S}'   
)

dt=S*1/resolution       

## ==== RUN the simulation  ==== ##

## This function append  the electric feild and the magnetic feild component at every specified time in hdf5 format
### mp.output_epsilon = dielectric profile in space
### until = end time   

sim.run(mp.at_beginning(mp.output_epsilon),
        mp.to_appended("ex", mp.at_every(2000*dt, mp.output_efield_x)),
        # mp.to_appended("ey", mp.at_every(60*dt, mp.output_efield_y)),
        # mp.to_appended("ez", mp.at_every(60*dt, mp.output_efield_z)),
        # mp.to_appended("hx", mp.at_every(60*dt, mp.output_hfield_x)),
        # mp.to_appended("hy", mp.at_every(60*dt, mp.output_hfield_y)),
        # mp.to_appended("hz", mp.at_every(60*dt, mp.output_hfield_z)),
        until=16000*dt)    

### ==== saving a particular slice of space (E_x) instead of full simulation box ==== ###

dt_MEEP = sim.fields.dt  # Get the actual time step 
print("MEEP's internal Δt:", dt_MEEP) 
print("Analytical Δt:", dt) 

### ==== To save 3-D data  ==== ###

# sim.run(mp.in_volume(mp.Volume(mp.Vector3(0,0,0), size=mp.Vector3(length_x+2*padding,0,0)), mp.to_appended("ex-slice", mp.output_efield_x)), until=16000*dt)
## mp.Vector3(0,0,0) represents the centre of the simulation box, i.e vaccum-gold interface. To save the slice along x , we choose full x axis in size.



