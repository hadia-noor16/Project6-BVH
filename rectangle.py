from __future__ import annotations

from typing import Tuple, Optional

from shape import Shape
from vector2d import Vector2D

Point = Tuple[float, float]


class Rectangle(Shape):
    """Axis-aligned bounding box used by the BVH. This starter version only contains
    the public API signatures"""

    def __init__(self, min_pos: Point, max_pos: Point):
        self.min_pos: Point = min_pos
        self.max_pos: Point = max_pos

    # ---------------------------------------------------------------
    # Shape interface – to be implemented
    # ---------------------------------------------------------------
    def get_min_surrounding_point(self) -> Point:  # noqa: D401
        min_x=min(self.a[0],self.b[0],self.c[0])
        min_y=min(self.a[1],self.b[1],self.c[1])
        
        return(min_x, min_y)
        raise NotImplementedError

    def get_max_surrounding_point(self) -> Point:  # noqa: D401
        max_x=max(self.a[0],self.b[0], self.c[0])
        max_y=max(self.a[1], self.b[1], self.c[1])
        
        return(max_x, max_y)
        raise NotImplementedError

    def get_center(self) -> Point:
        center_x= (self.a[0],self.b[0], self.c[0])/3
        center_y= (self.a[1], self.b[1], self.c[1])/3
        
        return(center_x, center_y)
        
        raise NotImplementedError

    def find_intersection(self, origin: Point, direction: Vector2D) -> Optional[Point]:
        
        dx=direction.get_x()
        dy=direction.get_y()
        
        edges= [
            (self.a,self.b),
            (self.b,self.c),
            (self.c,self.a)
        ]
        
        closest_point= None
        closest_distance = float("inf")
        
        for start,end in edges:
            #print(start,end)
            fx=end[0] - start[0]   # distance between edges of triangle
            fy=end[1] - start[1]
            
            denominator= dx*fy - dy*fx   # direction of ray with triangle edge
            
            if abs(denominator) <= self.EPSILON:
                continue
            
            origin_x= start[0] - origin[0]  # distance between ray's origin and start point of triangle
            origin_y= start[1] - origin[1]  
            
            t = (origin_x * fy - origin_y * fx )/ denominator   # 
            u = (origin_x * dy - origin_y * dx )/ denominator
        
        
        #raise NotImplementedError

    def contains_point(self, point: Point) -> bool:
        x, y = point

        return (
        self.min_pos[0] <= x <= self.max_pos[0]
        and self.min_pos[1] <= y <= self.max_pos[1]
    )
     #   raise NotImplementedError

    # ---------------------------------------------------------------
    # Additional helpers needed by BVH – to be implemented
    # ---------------------------------------------------------------
    #def does_ray_intersect(self, origin: Point, direction: Vector2D) -> bool:
        #raise NotImplementedError