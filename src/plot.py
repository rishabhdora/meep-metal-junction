import h5py
import numpy as np
import matplotlib.pyplot as plt

file_path = 'gaussian_bowtieMetal_Twidth_0.16_lambda_0.738_width_0.1_res120_S0.3-ex.h5'
dtMeep = 0.003
dt = 3.33 * dtMeep

try:
    with h5py.File(file_path, 'r', libver='latest', rdcc_nbytes=1024**3) as hdf:
        dataset = hdf['ex.r']

        x = np.linspace(0, 5, dataset.shape[0])
        y = np.linspace(0, 5, dataset.shape[1])
        z= np.linspace(0, 6, dataset.shape[2])
        z0 = dataset.shape[2] // 2
        x0 = dataset.shape[0] // 2
        y0 = dataset.shape[1] // 2
        t0 = [4]

        for ti in t0:
            data_slice = dataset[:, :, z0, ti]  # Only this slice is read into memory
            data_slice1 = dataset[x0, y0, :, ti]
            plt.figure(figsize=(6,5))
            plt.plot(z,data_slice1)
            plt.xlabel('z')
            plt.ylabel('E0')
            # plt.xlim(2,3)
            # plt.ylim(2,3)
            plt.title(f'Ex at z={z0}, t={2000*ti*dt:.2f}')
            plt.savefig(f"plots/fieldMetal(t0={ti}).png")
            plt.close()

            print(np.max(data_slice)/0.5)
            plt.figure(figsize=(6,4))
            contour = plt.contourf(x, y, data_slice.T/0.5, levels=300, cmap='RdBu_r')
            cbar = plt.colorbar(contour)
            cbar.set_ticks(np.arange(0, 3.0, 0.5))
            cbar.ax.tick_params(labelsize=18)  # Increase tick font size
            plt.xlim(2.3,2.6)
            plt.ylim(2.3,2.6)
            plt.xticks([2.3,2.4,2.5,2.6,2.7])
            plt.yticks([2.3,2.4,2.5,2.6,2.7])
            plt.tick_params(which='major', axis='both', direction="out", length=5, width=1.5, labelsize=18)
            plt.savefig(f"plots/2DfieldMetal(t0={ti}).png",dpi=1200, bbox_inches='tight')
            plt.close()
except Exception as e:
    print("Error opening file:", e)
