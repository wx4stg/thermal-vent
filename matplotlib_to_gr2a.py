from matplotlib import pyplot as plt
from matplotlib import colors as pltcolors
import numpy as np
import argparse
import cmweather
import cmocean
import seaborn as sns

parser = argparse.ArgumentParser(description="Convert a Matplotlib colormap to GR2A format.")
parser.add_argument("-o", "--output", type=str, help="Output file name for the GR2A colormap.")
parser.add_argument("-i", "--input", type=str, help="Input Matplotlib colormap name or filename with 'get_cmap' function.", default="viridis")
parser.add_argument("-p", "--product", type=str, help="Product name for the GR2A colormap.", default="BR")
parser.add_argument("--vmin", type=float, help="Minimum value for the colormap.", default=0.0)
parser.add_argument("--vmax", type=float, help="Maximum value for the colormap.", default=1.0)
parser.add_argument("--step", type=float, help="Step size for the colormap values.", default=1)
parser.add_argument("--unit", type=str, help="Unit for the colormap values.", default="DBZ")

if __name__ == "__main__":
    args = parser.parse_args()
    # Get the colormap data from viscm_output_cm
    if args.input.endswith('.py'):
        import importlib
        module = importlib.import_module(args.input.replace('.py', ''), package=None)
        cmap = module.get_cmap()
    else:
        cmap = plt.get_cmap(args.input)
    
    x_values = np.arange(args.vmin, (args.vmax + (args.step/2)), args.step)
    x_values_norm = (x_values - args.vmin) / (args.vmax - args.vmin)
    cmap_data = cmap(x_values_norm)[:, :3]*255
    cmap_data = np.round(cmap_data).astype(int).astype(str)
    # Join the RGB values into GR2A format
    cmap_str = '\n'.join([f"Color: {x_values[i]:.1f} {' '.join(row)}" for i, row in enumerate(cmap_data)])
    text = f"Product: {args.product}\nUnits: {args.unit}\nStep: {args.step}\n\n\n{cmap_str}\n"
    with open(args.output, 'w') as f:
        f.write(text)