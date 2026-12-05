"""Parametric Bottle — Built via revolve profile for clean, 100% robust solid geometry.

Units: mm. Origin: center of bottom face. +Z upward.
"""
import cadquery as cq

PARAMS = {
    "body_dia": 70.0,       # Main body outer diameter
    "body_height": 120.0,   # Height of cylindrical body section
    "shoulder_height": 30.0,# Height of tapered shoulder
    "neck_dia": 24.0,       # Neck outer diameter
    "neck_height": 20.0,    # Height of bottle neck
    "wall_t": 2.5,          # Wall thickness
}
PARAMS.update(globals().get("OVERRIDES", {}))
P = PARAMS
DENSITY_KG_M3 = 1040    # PET plastic density

r_body = P["body_dia"] / 2.0
r_neck = P["neck_dia"] / 2.0
h_body = P["body_height"]
h_sh = P["shoulder_height"]
h_neck = P["neck_height"]
wt = P["wall_t"]
total_h = h_body + h_sh + h_neck

# Define outer half-profile points in XZ plane (rotating around Z axis)
# X is radius, Z is height
outer_points = [
    (0.0, 0.0),                     # Center bottom
    (r_body, 0.0),                  # Bottom outer edge
    (r_body, h_body),               # Top of cylindrical body
    (r_neck, h_body + h_sh),        # Top of shoulder / base of neck
    (r_neck, total_h),              # Top of neck lip
    (0.0, total_h),                 # Center top (opening)
]

# Create outer bottle solid by revolving the outer profile around Z axis
bottle = (cq.Workplane("XZ")
          .polyline([
              (0.0, 0.0),
              (r_body, 0.0),
              (r_body, h_body),
              (r_neck, h_body + h_sh),
              (r_neck, total_h),
              (0.0, total_h)
          ])
          .close()
          .revolve(360, (0, 0, 0), (0, 0, 1)))

# Create inner cavity solid by revolving inner profile
r_inner = r_body - wt
r_neck_inner = r_neck - wt
inner_h = total_h - wt

inner = (cq.Workplane("XZ")
         .polyline([
             (0.0, wt),
             (r_inner, wt),
             (r_inner, h_body),
             (r_neck_inner, h_body + h_sh),
             (r_neck_inner, total_h + 1.0), # Cut through top opening
             (0.0, total_h + 1.0)
         ])
         .close()
         .revolve(360, (0, 0, 0), (0, 0, 1)))

# Cut inner cavity from outer bottle
result = bottle.cut(inner)
