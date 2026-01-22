import sys
import os

# Add Lumerical API path (adjust the path based on your Lumerical version and installation)
lumerical_api_path = r"C:\Program Files\ANSYS Inc\v252\Lumerical\api\python"
sys.path.append(lumerical_api_path)

import lumapi
fdtd = lumapi.FDTD()

# Load simulation file
fsp_file = r"C:\Users\Drjey\Documents\Nani\R&D\Simulation\FDTD\L135_r0.5um_Au40_Si_SiO2_resist_glass_conformal0_t_oxide_sweep\L135_Au40_Si_SiO2_t150_resist_glass.fsp"
print(f"Loading {fsp_file}...")
fdtd.load(fsp_file)

# Execute .lsf script by reading its contents
lsf_file = r"C:\Users\Drjey\Documents\Nani\R&D\Simulation\FDTD\RTA_plot.lsf"
print(f"Executing {lsf_file}...")

if not os.path.exists(lsf_file):
    raise FileNotFoundError(f"LSF file not found: {lsf_file}")
with open(lsf_file, "r") as f:
    lsf_code = f.read()
fdtd.eval(lsf_code)

# Close session
fdtd.close()
print("Session closed.")
