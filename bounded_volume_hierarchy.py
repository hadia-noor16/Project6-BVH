from __future__ import annotations

from typing import List, Set, Tuple, Optional

from bvh import BVH, SplitMethod
from shape import Shape
from vector2d import Vector2D
from rectangle import Rectangle
import random

Point = Tuple[float, float]


class BoundedVolumeHierarchy(BVH):

    def __init__(self, shape=None, left=None, right=None):
        self._split_method: SplitMethod = SplitMethod.SPLIT_MEDIAN
        self.root = None
        self.shape = None
        self.left = None
        self.right = None
        self.bounding_box = None
        self.height = 1
        

    # ------------------------------------------------------------------
    # Configuration
    # ------------------------------------------------------------------
    def set_split_method(self, split_method: SplitMethod) -> None:
        self._split_method= split_method
       # raise NotImplementedError

    # ------------------------------------------------------------------
    # Construction & mutation
    # ------------------------------------------------------------------
    def build_bvh(self, shape_list: List[Shape]) -> None:
        if not shape_list:
            self.root= None
            return
        
        self.root = self._build(shape_list, 0)
        
    
    def _build(self, shapes, depth):
        
        if (len(shapes) ==1):
            node= BoundedVolumeHierarchy()
            node.shape= shapes[0]
            
            node.bounding_box= Rectangle(
                shapes[0].get_min_surrounding_point(),
                shapes[0].get_max_surrounding_point()
            )
            
            return node
        
        # splitting by x_axis or y_axis
        
        axis= depth % 2
        
        sorted_shape= sorted(shapes, key=lambda shape: shape.get_center()[axis])   # sorting triangles on the basis of x or y co-ordinate
        
        mid_point= len(sorted_shape) // 2                               # dividing sorted_shape by 2 in length
        
        left_sorted= sorted_shape[:mid_point]                           # dividing left and right sub-trees
        right_sorted= sorted_shape[mid_point:]
        
        left_child = self._build(left_sorted, depth + 1)                # building left and right sub-tree
        right_child = self._build(right_sorted, depth + 1)
        
        node = BoundedVolumeHierarchy()                               # connect left child and right child to parent node
        node.left = left_child
        node.right = right_child
        
        
        # create bounding box both for both min and max points
        
        left_min = left_child.bounding_box.min_pos
        left_max = left_child.bounding_box.max_pos
        right_min = right_child.bounding_box.min_pos
        right_max = right_child.bounding_box.max_pos
        
       # print("left_min:", left_min)
        #print("left_max:", left_max)
        #print("right_min:", right_min)
        #print("right_max:", right_max)
        
        # define the min and max points of boundaing rectange
        
        min_point = (
        min(left_min[0], right_min[0]),
        min(left_min[1], right_min[1])
    )

        max_point = (
        max(left_max[0], right_max[0]),
        max(left_max[1], right_max[1])
    )
     
     
        node.bounding_box = Rectangle(min_point, max_point)
        
        node.height = 1 + max(
        left_child.height,
        right_child.height
    )

        return node
        
        #raise NotImplementedError

    def insert(self, shape: Shape) -> None:
        # TODO: implement
        
        # case 1 if the tree is empty
        
        if self.root is None:                       
            node=BoundedVolumeHierarchy()
            node.shape = shape                      # make this new insertion node a leaf
            node.bounding_box= Rectangle(
                shape.get_min_surrounding_point(),
                shape.get_max_surrounding_point()
            )
            self.root= node
            
            return
        # case 2 , if there is already a leaf node in a tree, then put that node in old_shape variable, because, new node will be inserted in second step
        
        if self.root.shape is not None:           
            
            old_shape= self.root .shape           
            left_leaf=BoundedVolumeHierarchy()
            left_leaf.shape=old_shape
            
            
            left_leaf.bounding_box= Rectangle(
                old_shape.get_min_surrounding_point(),
                old_shape.get_max_surrounding_point()
                
        )
            # the new inserted node passing in insert function will become right leaf
            right_leaf=BoundedVolumeHierarchy()
            right_leaf.shape=shape
            right_leaf.bounding_box= Rectangle(
                shape.get_min_surrounding_point(),
                shape.get_max_surrounding_point()
            )
            
            
            self.root.shape=None
            self.root.left= left_leaf
            self.root.right= right_leaf
            
            
            # create bounding both for both min and max points   
                    
            left_min = left_leaf.bounding_box.min_pos
            left_max = left_leaf.bounding_box.max_pos
            right_min = right_leaf.bounding_box.min_pos
            right_max = right_leaf.bounding_box.max_pos
                    
            
            # define the min and max points of boundaing rectange     
                    
            min_point = (
                min(left_min[0], right_min[0]),
                min(left_min[1], right_min[1])
                )
            
            max_point = (
                max(left_max[0], right_max[0]),
                max(left_max[1], right_max[1])
                )
            
            self.root.bounding_box = Rectangle(min_point, max_point)
                    
            self.root.height = 1 + max(
                    left_leaf.height,
                    right_leaf.height
                )
            
            return
        
        # case 3, insert C with A and B already present
        self.root = self._insert(self.root, shape)
        return
        
         
    def _insert(self, node, shape):
    
        if node.shape is not None:
            
            old_shape = node.shape
            
            # old shape becomes left leaf
            left_leaf = BoundedVolumeHierarchy()
            left_leaf.shape = old_shape
            left_leaf.bounding_box = Rectangle(
                old_shape.get_min_surrounding_point(),
                old_shape.get_max_surrounding_point()
            )
            
            # new inserted shape becomes right leaf
            right_leaf = BoundedVolumeHierarchy()
            right_leaf.shape = shape
            right_leaf.bounding_box = Rectangle(
                shape.get_min_surrounding_point(),
                shape.get_max_surrounding_point()
            )
            
            # node is no longer a leaf, it becomes the parent
            node.shape = None
            node.left = left_leaf
            node.right = right_leaf
            
            # # make bounding box around both children
            left_min = left_leaf.bounding_box.min_pos
            left_max = left_leaf.bounding_box.max_pos

            right_min = right_leaf.bounding_box.min_pos
            right_max = right_leaf.bounding_box.max_pos

            min_point = (
                min(left_min[0], right_min[0]),
                min(left_min[1], right_min[1])
            )
            
            max_point = (
            max(left_max[0], right_max[0]),
            max(left_max[1], right_max[1])
        )

            node.bounding_box = Rectangle(
                min_point,
                max_point
            )

            node.height = 1 + max(
                left_leaf.height,
                right_leaf.height
            )

            return node
        
        left = node.left
        right = node.right
        
        # Priority 1, if there is a leaf children, new triangles joins it

        left_is_leaf = left.shape is not None   #if this is leaf, new triangle goes here
        right_is_leaf = right.shape is not None
        
        if left_is_leaf and not right_is_leaf:
            node.left= self._insert(node.left, shape)
            
        elif right_is_leaf and not left_is_leaf:
            node.right= self._insert(node.right, shape)
            
        #Priority 2, if there is no leaf children, new triangle joins the node where bounding box has to expand less
            
        else:    #calculate which side (left/right) bounding box has to expand minimum to accomodate this triangle
            new_min = shape.get_min_surrounding_point()
            new_max = shape.get_max_surrounding_point()
            
            # Current left bounding box perimeter
            left_width = (
                left.bounding_box.max_pos[0]
                - left.bounding_box.min_pos[0]
            )

            left_height = (
                left.bounding_box.max_pos[1]
                - left.bounding_box.min_pos[1]
            )
            
            left_old_perimeter = 2 * (
                left_width + left_height
            )

            #left bounding box if new shape joins,             
            left_new_min = (
                min(left.bounding_box.min_pos[0], new_min[0]),
                min(left.bounding_box.min_pos[1], new_min[1])
            )

            left_new_max = (
                max(left.bounding_box.max_pos[0], new_max[0]),
                max(left.bounding_box.max_pos[1], new_max[1])
            )

            left_new_width = left_new_max[0] - left_new_min[0]
            left_new_height = left_new_max[1] - left_new_min[1]

            left_new_perimeter = 2 * (
                left_new_width + left_new_height
            )
            
            # left expansion calculation
            
            left_expansion = left_new_perimeter - left_old_perimeter
            
            #Current right bounding box height, width and perimeter
            right_width = (
                right.bounding_box.max_pos[0]
                - right.bounding_box.min_pos[0]
            )

            right_height = (
                right.bounding_box.max_pos[1]
                - right.bounding_box.min_pos[1]
            )

            right_old_perimeter = 2 * (
                right_width + right_height
            )

            # Right bounding box if new shape joins
            right_new_min = (
                min(right.bounding_box.min_pos[0], new_min[0]),
                min(right.bounding_box.min_pos[1], new_min[1])
            )

            right_new_max = (
                max(right.bounding_box.max_pos[0], new_max[0]),
                max(right.bounding_box.max_pos[1], new_max[1])
            )

            right_new_width = right_new_max[0] - right_new_min[0]
            right_new_height = right_new_max[1] - right_new_min[1]

            right_new_perimeter = 2 * (
                right_new_width + right_new_height
            )
            
            #right expansion calculation

            right_expansion = (
                right_new_perimeter - right_old_perimeter
            )
            
            # Priority 2 continues, LEss espansion calculation
            
            if left_expansion < right_expansion:
                node.left = self._insert(node.left, shape)

            elif right_expansion < left_expansion:
                node.right = self._insert(node.right, shape)
                
            # Priority 3, shorter sub-tree height
            
            elif left.height < right.height:
                node.left= self._insert(node.left, shape)
                
            elif right.height < left.height:
                node.right= self._insert(node.right, shape)
                
            # Priority 4, random chose if ties
            
            else:
                if random.choice ([True, False]):
                    node.left=self._insert(node.left, shape)
                    
                else:
                    node.right=self._insert(node.right, shape)
                    
        # Update current node's bounding box
        
        left_min = node.left.bounding_box.min_pos
        left_max = node.left.bounding_box.max_pos

        right_min = node.right.bounding_box.min_pos
        right_max = node.right.bounding_box.max_pos

        min_point = (
            min(left_min[0], right_min[0]),
            min(left_min[1], right_min[1])
        )

        max_point = (
            max(left_max[0], right_max[0]),
            max(left_max[1], right_max[1])
        )

        node.bounding_box = Rectangle(min_point, max_point)

        # Update current node's height

        node.height = 1 + max(
            node.left.height,
            node.right.height
        )

        return self._rebalance(node)
    
    def _rebalance(self, node):
    
        if node.shape is not None:
            return node

        balance = node.left.height - node.right.height

        if balance > 1:    #means left heavy, two cases possible
            # LR case   (right children of left child is heavy), left then rigth rotation
            if node.left.right.height > node.left.left.height:
                node.left = self._rotate_left(node.left)
            
            # LL case  (Left child of left is heavy)
            return self._rotate_right(node)

        # Right heavy case
        elif balance < -1:
            # RL case  (right then left rotation)
            if node.right.left.height > node.right.right.height:
                node.right = self._rotate_right(node.right)

            # RR case
            return self._rotate_left(node)

        return node
    
    # rebalance using right rotation
    
    def _rotate_right(self, node):
        new_root = node.left  # left becomes new root

        temp = new_root.right   # new root's right child goes in temp variable 

        new_root.right = node   # the old root becomes the right child of new root

        node.left = temp       # make temp the left child of old root
        
        self._update_node(node)
        self._update_node(new_root)

        return new_root
    
    def _rotate_left(self, node):
    
        new_root = node.right
        temp = new_root.left

        new_root.left = node
        node.right = temp

        self._update_node(node)
        self._update_node(new_root)

        return new_root

                            
    def _update_node(self, node):
    
        left_min = node.left.bounding_box.min_pos
        left_max = node.left.bounding_box.max_pos

        right_min = node.right.bounding_box.min_pos
        right_max = node.right.bounding_box.max_pos

        min_point = (
            min(left_min[0], right_min[0]),
            min(left_min[1], right_min[1])
        )

        max_point = (
            max(left_max[0], right_max[0]),
            max(left_max[1], right_max[1])
        )

        node.bounding_box = Rectangle(min_point, max_point)

        node.height = 1 + max(
            node.left.height,
            node.right.height
        )

    def remove(self, shape: Shape) -> None:
        
        if self.root is None:
            return

        self.root = self._remove(self.root, shape)

    def _remove(self,node, shape):
    
        # Case 1: Empty node
        if node is None:
            return None

        # Case 2: Node is a leaf
        if node.shape is not None:

            if node.shape == shape:
                return None

            return node

        # Case 3: Search both subtrees
        node.left = self._remove(node.left, shape)
        node.right = self._remove(node.right, shape)

        # Promote the remaining child
        if node.left is None:
            return node.right

        if node.right is None:
            return node.left

        # Update bounding box and height
        self._update_node(node)

        # Rebalance the tree
        return self._rebalance(node)

    # ------------------------------------------------------------------
    # Queries
    # ------------------------------------------------------------------
    def find_collision(self, point: Point) -> Set[Shape]:
        # TODO: implement
        result = set()

        self._find_collision(self.root, point, result)

        return result
    
    def _find_collision(self, node, point, result):
    
        if node is None:
            return

        min_point = node.bounding_box.min_pos
        max_point = node.bounding_box.max_pos

        if not (
            min_point[0] <= point[0] <= max_point[0]
            and
            min_point[1] <= point[1] <= max_point[1]
        ):
            return

        if node.shape is not None:

            if node.shape.contains_point(point):
                result.add(node.shape)

            return

        self._find_collision(node.left, point, result)
        self._find_collision(node.right, point, result)

    def intersect_ray(self, origin: Point, direction: Vector2D) -> Optional[Shape]:
        #the helper returns the closet triangle and its squared distance
        shape, distance = self._intersect_ray(
            self.root, origin, direction
        )

        return shape
    
    def _intersect_ray(self, node, origin, direction):
    
        # Case 1: If the tree or current node is empty, then no intersection is possible
        if node is None:
            return None, float("inf")

        # Case 2: If the current node is a leaf check whether the ray intersects the triangle
        if node.shape is not None:

            # Find the coordinates where the ray hits the triangle
            intersection = node.shape.find_intersection(
                origin, direction
            )

            # If the ray does not hit the triangle, return None and an infinite distance
            if intersection is None:
                return None, float("inf")

            # Calculate squared distance between the ray's origin and the intersection point
            distance = (
                (intersection[0] - origin[0]) ** 2
                + (intersection[1] - origin[1]) ** 2
            )

            # Return the triangle and its squared distance
            return node.shape, distance

        # Case 3: Current node is an internal parent

        # Check whether the ray intersects the parent's bounding box, If it does not, skip the entire subtree
        if not self._ray_hits_box(node.bounding_box, origin, direction):
            return None, float("inf")

        # Recursively search the left subtree
        # Get the closest triangle and distance from the left side
        left_shape, left_distance = self._intersect_ray(
            node.left, origin, direction
        )

        # Recursively search the right subtre and get the closest triangle and distance from the right side
        right_shape, right_distance = self._intersect_ray(
            node.right, origin, direction
        )

        # Compare both distances to find which triangle the ray intersects first
        if left_distance <= right_distance:
            return left_shape, left_distance

        # Otherwise, return the triangle from the right subtree
        return right_shape, right_distance
    
    def _ray_hits_box(self, box, origin, direction):
    
        # min position along the ray
        # Zero means the ray starts at its origin
        t_min = 0

        # Maximum position along the ray
        # Infinity means the ray extends indefinitely
        t_max = float("inf")

        # Store the x and y components of the ray's direction
        directions = [direction.x, direction.y]

        # Check both coordinate axes
        for i in range(2):

            # If direction is zero along x axis, the ray is parallel to the corresponding box boundaries
            if directions[i] == 0:

                # if the origin is outside the box along this axis, the ray cannot intersect the bounding box
                if not box.min_pos[i] <= origin[i] <= box.max_pos[i]:
                    return False

            else:

                # calculate where the ray reaches the min boundary of the bounding box
                t1 = (box.min_pos[i] - origin[i]) / directions[i]

                # calculate where the ray reaches the max boundary of the bounding box
                t2= (box.max_pos[i] - origin[i]) / directions[i]

                # update the point where the ray enters the box
                t_min = max(t_min, min(t1, t2))

                # update the point where the ray exits the box
                t_max = min(t_max, max(t1, t2))

    
                if t_min > t_max:
                    return False

        # The ray intersects the bounding box
        return True

    # ------------------------------------------------------------------
    # Diagnostics
    # ------------------------------------------------------------------
    def __str__(self) -> str:  # noqa: Dunder missing
    
        lines = []
        self._str_helper(self.root, 0, lines)

        return "\n".join(lines)


    def _str_helper(self, node, depth, lines):

        if node is None:
            return

        indent = "\t" * depth

        # Display triangle vertices for leaf nodes
        if node.shape is not None:

            lines.append(
                indent + f"{node.shape.a} {node.shape.b} {node.shape.c}"
            )

        # Display bounding box for internal nodes
        else:

            lines.append(
                indent + f"[{node.bounding_box.min_pos}, {node.bounding_box.max_pos}]"
            )

            # Preorder traversal
            self._str_helper(node.left, depth + 1, lines)
            self._str_helper(node.right, depth + 1, lines)
    
