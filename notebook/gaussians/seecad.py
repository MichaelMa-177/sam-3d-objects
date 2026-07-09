import open3d as o3d
import numpy as np

def load_and_visualize_ply(file_path):
    """
    Load and visualize a PLY file
    
    Args:
        file_path (str): Path to the PLY file
    """
    # Load the PLY file
    pcd = o3d.io.read_point_cloud(file_path)
    
    # Print point cloud information
    print(f"Point cloud loaded from: {file_path}")
    print(f"Number of points: {len(pcd.points)}")
    print(f"Has normals: {pcd.has_normals()}")
    print(f"Has colors: {pcd.has_colors()}")
    
    # Visualize
    o3d.visualization.draw_geometries([pcd])

if __name__ == "__main__":
    ply_file = "/data/mmw/test/sam-3d-objects/notebook/gaussians/single/cup.ply"  # Replace with your PLY file path
    load_and_visualize_ply(ply_file)