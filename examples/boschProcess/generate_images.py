"""
Generate images from VTP and VTU files
Requires: pyvista
Install: pip install pyvista
"""

# cd E:\MachineLearning\data\py\ViennaPS2\ViennaPS\examples\boschProcess
# & E:/Users/anaconda3/envs/ViennaPS/python.exe generate_images.py

import pyvista as pv
import os
from pathlib import Path

def generate_images(folder_path="Dates", output_folder="picture"):
    """Generate PNG images from all VTP and VTU files"""
    
    # Create output folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)
    
    # Find all VTP and VTU files
    vtp_files = sorted(Path(folder_path).glob("boschProcessSimulate_*.vtp"))
    vtu_files = sorted(Path(folder_path).glob("*_volume.vtu"))
    
    all_files = vtp_files + vtu_files
    
    if not all_files:
        print(f"No VTP or VTU files found in {folder_path}")
        return
    
    print(f"Found {len(all_files)} files to process")
    print(f"Saving images to {output_folder}/")
    
    for i, file_path in enumerate(all_files, 1):
        try:
            filename = os.path.basename(file_path)
            output_name = os.path.splitext(filename)[0] + ".png"
            output_path = os.path.join(output_folder, output_name)
            
            print(f"[{i}/{len(all_files)}] Processing {filename}...", end=" ")
            
            # Read mesh
            mesh = pv.read(str(file_path))
            
            # Create plotter
            plotter = pv.Plotter(off_screen=True, window_size=(1200, 900))
            plotter.add_mesh(mesh, color='tan', show_edges=True)
            plotter.set_scale(zscale=2)
            plotter.camera_position = 'xy'
            plotter.add_title(f"Bosch Process - {filename}")
            
            # Save screenshot
            plotter.screenshot(output_path)
            plotter.close()
            
            print("✓ Done")
            
        except Exception as e:
            print(f"✗ Error: {e}")
    
    print(f"\nAll images saved to {output_folder}/ folder")

if __name__ == "__main__":
    generate_images()
