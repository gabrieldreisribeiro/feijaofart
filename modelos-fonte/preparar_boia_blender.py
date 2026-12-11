import bpy, sys, numpy as np
argv = sys.argv[sys.argv.index("--") + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=argv[0], merge_vertices=True)
o = [x for x in bpy.context.scene.objects if x.type == 'MESH'][0]
print("FACES", len(o.data.polygons))
m = o.modifiers.new("d", 'DECIMATE'); m.ratio = 7000 / len(o.data.polygons)
bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.modifier_apply(modifier="d")
print("DEC", len(o.data.polygons))
o.name = o.data.name = "boia"
v = np.array([(o.matrix_world @ p.co)[:] for p in o.data.vertices])  # blender: x, y(=-gz), z(=gy)
r = np.hypot(v[:, 0], v[:, 1]); y = v[:, 2]
for a in np.arange(0, 0.52, 0.02):
    s = (r >= a) & (r < a + 0.02)
    if s.any(): print(f"PERFIL r={a:.2f}-{a+0.02:.2f} ymax={y[s].max():.3f} ymin={y[s].min():.3f}")
for img in bpy.data.images:
    print("IMG", img.name, img.size[:])
    if img.size[0] > 1024: img.scale(1024, 1024)
bpy.ops.export_scene.gltf(filepath=argv[1], export_format='GLB', export_image_format='JPEG', export_jpeg_quality=85)
