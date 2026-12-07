from __future__ import annotations

from typing import Optional, Tuple

from shape import Shape
from vector2d import Vector2D

Point = Tuple[float, float]


class Triangle(Shape):

    def __init__(self, a: Point, b: Point, c: Point):
        self.a: Point = a
        self.b: Point = b
        self.c: Point = c

    # ------------------------------------------------------------------
    # Shape interface – to be implemented
    # ------------------------------------------------------------------
    def get_min_surrounding_point(self) -> Point:
         min_x = min(self.a[0], self.b[0], self.c[0])
         min_y = min(self.a[1], self.b[1], self.c[1])

         return (min_x, min_y)

    def get_max_surrounding_point(self) -> Point:
         max_x = max(self.a[0], self.b[0], self.c[0])
         max_y = max(self.a[1], self.b[1], self.c[1])

         return (max_x, max_y)

    def get_center(self) -> Point:
        center_x= (self.a[0] + self.b[0] + self.c[0])/ 3
        center_y= (self.a[1] + self.b[1] + self.c[1])/3
        
        return (center_x, center_y)
       # raise NotImplementedError

    def find_intersection(self, origin: Point, direction: Vector2D) -> Optional[Point]:
    
        vertices = [self.a, self.b, self.c]

        dx = direction.x   # direction of ray
        dy = direction.y

        closest_t = float("inf")  #starting the closest point with infinity
        intersection = None

        for i in range(3):

            a = vertices[i]
            b = vertices[(i + 1) % 3]

            ex = b[0] - a[0]   #triangle edge direction
            ey = b[1] - a[1]

            denominator = dx * ey - dy * ex

            if denominator == 0:
                continue

            ox = a[0] - origin[0]
            oy = a[1] - origin[1]

            t = (ox * ey - oy * ex) / denominator  #position along the ray
            u = (ox * dy - oy * dx) / denominator  #position along the edge

            if t >= 0 and 0 <= u <= 1:

                if t < closest_t:

                    closest_t = t

                    intersection = (
                        origin[0] + t * dx,
                        origin[1] + t * dy
                    )

        return intersection

    def contains_point(self, point: Point) -> bool:
    
        vertices = [self.a, self.b, self.c]
        signs = []

        for i in range(3):

            a = vertices[i]
            b = vertices[(i + 1) % 3]

            cross = ((b[0] - a[0]) * (point[1] - a[1])
                     - (b[1] - a[1]) * (point[0] - a[0]))

            signs.append(cross)

        return all(s >= 0 for s in signs) or all(s <= 0 for s in signs)
        
        

        
    # ------------------------------------------------------------------
    # Dunder helpers
    # ------------------------------------------------------------------
    def __repr__(self) -> str:
        return f"Triangle({self.a}, {self.b}, {self.c})"

    def __eq__(self, other):
        if not isinstance(other, Triangle):
            return False
        return self.a == other.a and self.b == other.b and self.c == other.c

    def __hash__(self):
        return hash((self.a, self.b, self.c)) 