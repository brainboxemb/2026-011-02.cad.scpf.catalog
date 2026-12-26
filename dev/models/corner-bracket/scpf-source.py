"""Shared CornerBracket with the preserved OpenSCAD fixing geometry.

The standalone component and wooden HUB75 assemblies import this exact class.
The 2D XZ profile carries the 0.6 mm arm-tip print relief, while native
SolidCraft features add the inside R4 fillet, broad-face chamfers and four
recessed M5 clearance seats.
"""
from math import sqrt

from scpf import Axis, AxisLine, Edges, Polygon2D, Sketch, component


@component
class CornerBracket:
    arm_width = 24.0
    arm_height = 12.0
    horizontal_arm_length = 60.0
    vertical_arm_length = 60.0

    outer_corner_chamfer = 6.0
    arm_end_chamfer = 3.0
    side_edge_chamfer = 2.0
    elephant_foot_relief = 0.6
    inside_corner_radius = 4.0

    plywood_thickness = 12.0
    bolt_offset = 12.0
    bolt_spacing = 18.0
    bolt_y_offset = 0.0
    bolt_diameter = 5.0
    bolt_clearance = 0.4
    head_diameter = 10.0
    head_clearance = 0.4
    head_recess = 1.0
    bolt_hole_edge_relief = 0.2

    def _bolt_seat(self, body, *, name, outside, axis):
        """Cut the full concentric screw seat from one axial section."""
        bore = (self.bolt_diameter + self.bolt_clearance) / 2
        head = (self.head_diameter + self.head_clearance) / 2
        relief = self.bolt_hole_edge_relief
        recess = self.head_recess
        thickness = self.arm_height
        # A 90-degree included cone has a 45-degree half-angle.
        cone_end = recess + head - bore

        # (depth into the arm, radius). Both edge reliefs are shallow
        # cylindrical steps, not chamfers. Keep the original fixing geometry.
        section = (
            (0, 0),
            (0, head + relief),
            (relief, head + relief),
            (relief, head),
            (recess, head),
            (cone_end, bore),
            (thickness - relief, bore),
            (thickness - relief, bore + relief),
            (thickness, bore + relief),
            (thickness, 0),
        )
        x, y, z = outside
        # Both axes lie in the same XZ section plane. The horizontal
        # arm drills towards -Z, the vertical arm towards +X.
        if axis == Axis.Z:
            points = [(x + radius, z - depth) for depth, radius in section]
        else:
            points = [(x + depth, z + radius) for depth, radius in section]

        with Sketch(name=name, plane="XZ", offset=y) as profile:
            Polygon2D(points, plane="XZ", world=True)
        return body - profile.revolve(axis=AxisLine(axis, origin=outside))

    def build(self):
        w = self.arm_height
        h = self.horizontal_arm_length
        v = self.vertical_arm_length
        end = self.arm_end_chamfer
        outer = self.outer_corner_chamfer
        ef = self.elephant_foot_relief

        # Preserve the OpenSCAD base_profile_2d() topology. The two 0.6 mm tip
        # reliefs belong in this profile; a sweep-edge chamfer across the whole
        # 24 mm width is not geometrically equivalent.
        points = [
            ("i_corner", (0, 0)),
            ("tip_hor_relief", (h - ef, 0)),
            ("o_hor_tip", (h, ef)),
            ("o_hor_bevel", (h, w - end)),
            ("o_hor", (h - end, w)),
            ("o_corner", (-w + outer, w)),
            ("o_vert", (-w, w - outer)),
            ("o_vert_bevel", (-w, -v + end)),
            ("o_vert_end", (-w + end, -v)),
            ("tip_vert_relief", (-ef, -v)),
            ("v_tip", (0, -v + ef)),
        ]

        with Sketch(name="Profile", plane="XZ") as sketch:
            Polygon2D(points, plane="XZ", world=True)

        body = sketch.extrude(self.arm_width, sym=True)

        body = body.fillet(
            self.inside_corner_radius,
            edges=Edges.from_vertices("i_corner"),
        )
        # The two tiny tip-relief diagonals deliberately use `tip_*` names,
        # not `o_*`: including them in the 2 mm side chamfer makes the native
        # blend rails overrun those 0.6 mm faces. OpenSCAD treats that local
        # junction separately in arm_tip_relief_cuts().
        body = body.chamfer(
            self.side_edge_chamfer,
            edges=Edges.from_profile("o_*", sides="both"),
        )
        # Broad-face elephant-foot relief starts on the inside horizontal edge;
        # SolidCraft's tangent propagation carries it around the R4 corner.
        body = body.chamfer(
            self.elephant_foot_relief,
            edges=Edges.from_profile("i_corner", sides="both"),
        )

        # Preserve OpenSCAD arm_tip_relief_cuts(): one triangular prism at the
        # horizontal and vertical arm tip on each printable broad face.
        #
        # The positive-Y cutters use the reference rotations directly. The
        # mirrored negative-Y cutters use the mirrored local Sketch frame and
        # a negative extrusion direction, which is the exact reflected prism
        # without expanding the cutter into hand-written world coordinates.
        s2 = sqrt(2) / 2
        cut_length = self.side_edge_chamfer * sqrt(2) + 2
        wedge_points = [
            (-self.elephant_foot_relief - 1, -1),
            (1, -1),
            (1, self.elephant_foot_relief + 1),
        ]
        wedge_frames = (
            (
                "Horizontal tip relief +Y",
                (
                    self.horizontal_arm_length - self.side_edge_chamfer - s2,
                    self.arm_width / 2 + s2,
                    0,
                ),
                (90, 0, 45),
                cut_length,
            ),
            (
                "Horizontal tip relief -Y",
                (
                    self.horizontal_arm_length - self.side_edge_chamfer - s2,
                    -(self.arm_width / 2 + s2),
                    0,
                ),
                (90, 0, -45),
                -cut_length,
            ),
            (
                "Vertical tip relief +Y",
                (
                    0,
                    self.arm_width / 2 - self.side_edge_chamfer - s2,
                    -self.vertical_arm_length - s2,
                ),
                (0, 45, 90),
                cut_length,
            ),
            (
                "Vertical tip relief -Y",
                (
                    0,
                    -(self.arm_width / 2 - self.side_edge_chamfer - s2),
                    -self.vertical_arm_length - s2,
                ),
                (180, 45, -90),
                -cut_length,
            ),
        )
        for name, origin, rotation, distance in wedge_frames:
            with Sketch(
                name=name,
                plane="XY",
                origin=origin,
                rotation=rotation,
            ) as wedge:
                Polygon2D(wedge_points)
            body = body - wedge.extrude(distance)

        first = self.plywood_thickness + self.bolt_offset
        second = first + self.bolt_spacing
        y = self.bolt_y_offset

        for index, x in enumerate((first, second), 1):
            body = self._bolt_seat(
                body,
                name=f"Horizontal bolt seat {index}",
                outside=(x, y, w),
                axis=Axis.Z,
            )

        for index, z in enumerate((-first, -second), 1):
            body = self._bolt_seat(
                body,
                name=f"Vertical bolt seat {index}",
                outside=(-w, y, z),
                axis=Axis.X,
            )

        return body
