# R15 Animation Investigation Checklist

1. Record whether target is standard R15, custom Motor6D rig or skinned mesh.
2. Test one simple joint animation end to end before building a full attack sequence.
3. Confirm rig hierarchy, joint axes and import/export compatibility.
4. Inspect pose at start/end, looping, priorities and blending with default walk/idle.
5. Drive gameplay events using animation markers where appropriate; server validates hits and damage independently.
6. Test replication and interruption / respawn cleanup.

Status: preliminary guide. Blender-R15 pipeline tutorial verification is pending in [[RESEARCH BACKLOG]].
