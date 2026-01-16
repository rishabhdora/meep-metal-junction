#!/bin/bash
#SBATCH -t 5-00:00:00
#SBATCH --mem=100GB
#SBATCH -p standard
#SBATCH -o gaus_out 
#SBATCH -J gaus 
 
\date

module load meep/b3

# For 100 nm (0.1 micro meter) junction in x-direction with 738 nm wavelength
RESOLUTIONS=(120)
WIDTHS=(0.1)
FCEN_VALUES=(0.738)
COURANT=(0.3)
FW=(0.16)
 
# Loop through each resolution, width, and fcen
for resolution in "${RESOLUTIONS[@]}"; do
    for w in "${WIDTHS[@]}"; do
        for fcen in "${FCEN_VALUES[@]}"; do
            for S in "${COURANT[@]}"; do
                for A in "${FW[@]}"; do
                    python gaussian.py --resolution "$resolution" --w "$w" --fcen "$fcen" --S "$S" --A "$A"
                done
            done
        done
    done
done
 
\date