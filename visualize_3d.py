import open3d as o3d
import numpy as np
from PIL import Image

def visualize_as_3d(image_path):
    # 1. Load the image
    img = Image.open(image_path).convert('RGB')
    img_array = np.array(img)
    
    # 2. Extract dimensions
    height, width, _ = img_array.shape
    
    # 3. Create grid of (x, y) coordinates
    x = np.linspace(0, width - 1, width)
    y = np.linspace(0, height - 1, height)
    xv, yv = np.meshgrid(x, y)
    
    # 4. Use brightness (grayscale) to determine Z (depth)
    # Since the image is dark with light points, bright = high/closer
    gray_img = np.array(img.convert('L'))
    z = gray_img.flatten() * 0.5  # Scale factor 0.5 for depth intensity
    
    # 5. Build the point cloud (XYZ)
    points = np.vstack((xv.flatten(), yv.flatten(), z)).T
    
    # 6. Extract colors (Normalized to 0.0 - 1.0)
    colors = img_array.reshape(-1, 3) / 255.0
    
    # 7. Create Open3D PointCloud object
    pcd = o3d.geometry.PointCloud()
    pcd.points = o3d.utility.Vector3dVector(points)
    pcd.colors = o3d.utility.Vector3dVector(colors)
    
    # 8. Flip the axes so the face is upright
    pcd.transform([[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, 0], [0, 0, 0, 1]])
    
    # 9. Run the interactive visualizer
    print("Opening 3D viewer... Use your mouse to rotate and zoom.")
    o3d.visualization.draw_geometries([pcd], window_name="3D Point Cloud Visualizer")

if __name__ == "__main__":
    # Replace with your actual filename
    visualize_as_3d(r"C:\Users\sharm\OneDrive\画像\WhatsApp Image 2026-02-10 at 7.53.17 PM.jpeg")