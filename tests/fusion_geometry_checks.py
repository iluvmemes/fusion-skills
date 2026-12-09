"""Run inside Fusion's Python API as a read-only script. All geometry is transient."""
import json
import math

import adsk.core
import adsk.fusion


def run(_context):
    app = adsk.core.Application.get()
    manager = adsk.fusion.TemporaryBRepManager.get()
    point = adsk.core.Point3D.create
    vector = adsk.core.Vector3D.create

    def wire(start, end):
        line = adsk.core.Line3D.create(point(*start), point(*end))
        body, _ = manager.createWireFromCurves([line])
        return body

    def cylinder(radius, bottom, top):
        return manager.createCylinderOrCone(
            point(0, 0, bottom), radius, point(0, 0, top), radius
        )

    # Looking down Z conceals the middle section's 0.2 mm displacement.
    rail = wire((-1, 0, 0), (1, 0, 0))
    def gaps_mm(middle_z):
        gaps = []
        for x, z in [(-1, 0), (0, middle_z), (1, 0)]:
            section = wire((x, -1, z), (x, 1, z))
            gap = app.measureManager.measureMinimumDistance(
                section.edges.item(0), rail.edges.item(0)
            ).value
            gaps.append(round(10 * gap, 6))
        return gaps

    before, after = gaps_mm(0.02), gaps_mm(0)
    assert before == [0, 0.2, 0] and after == [0, 0, 0], (before, after)

    # A wall check should reject a thinner body even though both are valid solids.
    def wall_case(inner_radius):
        outer = cylinder(0.5, 0, 1)
        bore = cylinder(inner_radius, -0.1, 1.1)
        assert manager.booleanOperation(
            outer, bore, adsk.fusion.BooleanTypes.DifferenceBooleanType
        )
        assert outer.isSolid
        section = manager.planeIntersection(
            outer, adsk.core.Plane.create(point(0, 0, 0.5), vector(0, 0, 1))
        )
        radii = sorted(set(round(edge.geometry.radius * 10, 6) for edge in section.edges))
        assert len(radii) == 2, radii
        wall = round(radii[1] - radii[0], 6)
        # A cylindrical side sheet is visually similar, but has no enclosed volume.
        side = next(face for face in outer.faces
                    if adsk.core.Cylinder.cast(face.geometry) is not None)
        copied_face = manager.copy(side)
        assert not copied_face.isSolid
        return wall

    # A coincident mirror seam can still have an angular break.
    def mirrored_planes(tilt_degrees):
        rise = math.tan(math.radians(tilt_degrees))
        faces = []
        for x in (-1, 1):
            corners = [(0, -1, 0), (x, -1, rise), (x, 1, rise), (0, 1, 0)]
            lines = [adsk.core.Line3D.create(point(*a), point(*b))
                     for a, b in zip(corners, corners[1:] + corners[:1])]
            boundary, _ = manager.createWireFromCurves(lines)
            faces.append(manager.createFaceFromPlanarWires([boundary]))
        gap_mm = app.measureManager.measureMinimumDistance(
            faces[0].faces.item(0), faces[1].faces.item(0)
        ).value * 10
        normals = [adsk.core.Plane.cast(f.faces.item(0).geometry).normal for f in faces]
        angle = math.degrees(normals[0].angleTo(normals[1]))
        return [round(gap_mm, 6), round(min(angle, 180 - angle), 6)]

    mirror_cases = [mirrored_planes(10), mirrored_planes(0)]
    assert mirror_cases == [[0, 20], [0, 0]], mirror_cases
    measured = [wall_case(0.35), wall_case(0.37)]
    assert all(math.isclose(a, b) for a, b in zip(measured, [1.5, 1.3])), measured
    print(json.dumps(dict(fusion=app.version, rail_before_mm=before,
                          rail_after_mm=after, mirror_gap_mm_and_angle_deg=mirror_cases,
                          walls_mm=measured, copied_side_solid=False)))
