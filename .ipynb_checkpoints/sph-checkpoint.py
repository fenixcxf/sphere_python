import pyvista as pyv
import numpy as np
import math
import vtk
from dataclasses import dataclass
from typing import Union, Tuple

# Generating spiral through a sphere https://perswww.kuleuven.be/~u0017946/publications/Papers97/art97a-Saff-Kuijlaars-MI/Saff-Kuijlaars-MathIntel97.pdf
def create_sphere_points(center, radius, num_points):
    # Generate points along a spiral trajectory on the surface of the sphere
    inv_sqrt_n = 1.0 / math.sqrt(num_points)
    phi = 0.0
    points = []

    for i in range(num_points):
        # Compute polar coordinates of marker positions
        ck = -1.0 + (2.0 * i) / (num_points - 1)
        theta = math.acos(ck)

        if i == 0 or i == num_points - 1:
            phi = 0.0
        else:
            phi = (phi + 3.6 * inv_sqrt_n / math.sqrt(1 - ck**2)) % (2 * math.pi)

        # Convert to Cartesian coordinates
        x = center[0] + radius * np.sin(theta) * np.cos(phi)
        y = center[1] + radius * np.sin(theta) * np.sin(phi)
        z = center[2] + radius * np.cos(theta)

        # Append the coordinates to the points list
        points.append([x, y, z,])

    # Convert the list to a NumPy array
    points = np.array(points)
    return points



# Example usage: Create two point clouds representing spheres with different radii
center = (0, 0, 0)
radius1 = 5
radius2 = 4
num_points = 20

points1 = create_sphere_points(center, radius1, num_points)
points2 = create_sphere_points(center, radius2, num_points)
print("coordinates:")
#print("1:",points1)
#print("2:",points2)
point=np.vstack((points1,points2))
print("3:",point)

# Create two PyVista point clouds
#point_cloud1 = pyv.PolyData(points1)
#point_cloud2 = pyv.PolyData(points2)
point_cloud = pyv.PolyData(point)

# Create arrays for IDs and add them as scalars to the point clouds for color-coding

ids1 = np.arange(len(points1))
ids2 = np.arange(len(points1), len(point))
print(ids1, ids2)
point_cloud['Point ID'] = np.concatenate((ids1, ids2))

# Compute the 3D Delaunay triangulation for each point cloud
#delaunay1 = point_cloud1.delaunay_3d()
#delaunay2 = point_cloud2.delaunay_3d()
delaunay = point_cloud.delaunay_3d(alpha=2.0,tol=0.000001,offset=2.5,progress_bar=False)
#vtk_delaunay = delaunay.cell_connectivity()
#edges = vtk_delaunay.GetEdgeTable()
edges=delaunay.extract_all_edges()
#edges.save('edges.ply',binary=False,texture=None,recompute_normals=True)

#get neighbouring particles,id and coordinates


from dataclasses import dataclass
from typing import Union, Tuple, Dict

@dataclass
class Point:
    id: int
    coord: Union[None, Tuple[float]]
    neighbors: Tuple[int]

def map_points(delaunay):
    pt_map: Dict[int, Point] = dict()
    for i in range(delaunay.n_points):
        pt_map[i] = Point(
            id=i,
            coord=tuple(delaunay.points[i, :]),
            neighbors=tuple(delaunay.point_neighbors(i))
        )
    return pt_map
pts = map_points(delaunay)    

for i in range(delaunay.n_cells):
    cell = delaunay.get_cell(i)
    for j in range(cell.GetNumberOfPoints()):
        coord = cell.GetPoints().GetPoint(j)
        idx = cell.point_ids[j]
        print(f"{idx=}, {coord=},{pts[idx].coord=}")
        if coord != pts[idx].coord:
           print(f"{idx=} FAILED")
print("DONE")

#calculate edge lengths
#cell_lengths = delaunay.compute_cell_sizes(length=True,area=False,volume=False,progress_bar=False)
#edge_lengths = cell_lengths['Length']


#for i in range(edges.GetNumberOfEdges()):
#    edge = edges.GetNextEdge()
#    p1_id, p2_id = edges.GetEndPoints(edge)
#    p1 = point_cloud.points[p1_id]
#    p2 = point_cloud.points[p2_id]
#    distances[i] = np.linalg.norm(p1 - p2)


# Print the distances between connected points
#print("Distances between connected points:")
#print(edges)





# Print the edge lengths
#print(delaunay)
#print("Edge Lengths:")
#print(edge_lengths)


# Plot the point clouds and their Delaunay triangulations using PyVista's plotting capabilities
#edges.plot(line_width=1,color='k')
#p = pyv.Plotter()
#p.add_mesh(delaunay, color='lightblue', opacity=0.5, show_edges=True)
#p.add_points(point_cloud, scalars='Point ID', cmap='coolwarm', point_size=6)
#p.add_mesh(pyv.Sphere(center=center, radius=radius1), color='red', opacity=0.2)
#p.add_mesh(pyv.Sphere(center=center, radius=radius2), color='blue', opacity=0.2)
#p.show()

