"""
Visualize boschProcess simulation results
Requires: pyvista
Install: pip install pyvista
"""
import pyvista as pv
import os
from pathlib import Path

def visualize_vtp_files(folder_path=".", pattern="boschProcessSimulate_*.vtp"):
    """Visualize all VTP surface mesh files"""
    vtp_files = sorted(Path(folder_path).glob(pattern))
    
    if not vtp_files:
        print(f"No VTP files found matching {pattern}")
        return
    
    print(f"Found {len(vtp_files)} VTP files")
    
    # Create a plotter for animation
    plotter = pv.Plotter()
    
    # Read first file to set up the plot
    mesh = pv.read(str(vtp_files[0]))
    plotter.add_mesh(mesh, color='tan', show_edges=True)
    plotter.set_scale(zscale=2)
    plotter.camera_position = 'xy'
    plotter.add_title("Bosch Process Simulation")
    
    # Show the result
    plotter.show()

def visualize_single_file(filename):
    """Visualize a single VTP or VTU file"""
    if not os.path.exists(filename):
        print(f"File not found: {filename}")
        return
    
    mesh = pv.read(filename)
    mesh.plot(color='tan', show_edges=True)

def create_animation_gif(folder_path=".", pattern="boschProcessSimulate_*.vtp", output_name="bosch_animation.gif"):
    """Create an animated GIF from all VTP files"""
    vtp_files = sorted(Path(folder_path).glob(pattern))
    
    if not vtp_files:
        print(f"No VTP files found matching {pattern}")
        return
    
    print(f"Creating animation from {len(vtp_files)} frames...")
    
    plotter = pv.Plotter(off_screen=True)
    plotter.open_gif(output_name)
    
    for i, vtp_file in enumerate(vtp_files):
        mesh = pv.read(str(vtp_file))
        plotter.clear()
        plotter.add_mesh(mesh, color='tan', show_edges=True)
        plotter.set_scale(zscale=2)
        plotter.camera_position = 'xy'
        plotter.add_title(f"Bosch Process - Step {i}")
        plotter.write_frame()
    
    plotter.close()
    print(f"Animation saved to {output_name}")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "gif":
        # Create animation
        create_animation_gif()
    elif len(sys.argv) > 1:
        # Visualize specific file
        visualize_single_file(sys.argv[1])
    else:
        # Visualize all VTP files
        visualize_vtp_files()
