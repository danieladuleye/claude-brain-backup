# Study Notes: Creating a Stylized Gas Station in Blender (`SeJ81RYl8lg`)

- **Video URL:** https://www.youtube.com/watch?v=SeJ81RYl8lg
- **Duration:** 30m 51s (49k+ views)
- **Style Focus:** Modern Stylized Game-Ready Gas Station & Convenience Store (clean modular topology, island layout, Smooth by Angle)

## Key Construction & Lookdev Takeaways

1. **Rounded-End Concrete Pump Islands**
   - Model each fuel pump island as a raised stadium/capsule-shaped concrete pad (`Bevel` on corners + top curb edge) supporting both the fuel dispensers and the canopy support columns.
2. **Stepped Canopy Columns & Architectural Trim**
   - Give every canopy support column a stepped concrete base plinth (`Extrude` + `Scale`) so columns anchor visually into the pump island rather than poking straight out of the asphalt.
3. **Layered Fuel Dispenser Silhouette**
   - Build dispensers with clear tiered reads: plinth base -> lower access panel -> projecting angled mid-ledge -> card reader/keypad recess -> upper digital price screen bay -> top brand header -> side-mounted nozzle handle & holster.
4. **Paneling & Smooth-by-Angle Polish**
   - Add crisp vertical stiffener ribs on metal service props (ice chest, AC units, side service doors, dumpsters) and use `Smooth by Angle (30°)` with small bevels so stylized surfaces catch clean specular rims in both Cycles and game engines (Roblox/GLB).
