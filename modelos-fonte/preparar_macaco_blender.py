import bpy, bmesh, sys, math
import numpy as np
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]
src, dst = argv[0], argv[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src, merge_vertices=True)
P = {o.name: o for o in bpy.context.scene.objects if o.type == 'MESH'}
for n, o in P.items():
    print("FACES", n, len(o.data.polygons))

def sel_only(objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]

# 1. decimar
target = {"tripo_part_0": 9000, "tripo_part_1": 8000, "tripo_part_5": 2500}
for n, o in P.items():
    t = target.get(n, 1500)
    nf = len(o.data.polygons)
    if nf > t:
        m = o.modifiers.new("dec", 'DECIMATE'); m.ratio = t / nf
        sel_only([o]); bpy.ops.object.modifier_apply(modifier="dec")
    print("DEC", n, len(o.data.polygons))

def tex_array(o):
    mat = o.data.materials[0]
    img = next(nd.image for nd in mat.node_tree.nodes if nd.type == 'TEX_IMAGE')
    w, h = img.size
    a = np.array(img.pixels[:], dtype=np.float32).reshape(h, w, 4)
    return a, w, h

def face_colors(o):
    a, w, h = tex_array(o)
    me = o.data
    uv = me.uv_layers.active.data
    cols = []
    for p in me.polygons:
        u = sum(uv[i].uv[0] for i in p.loop_indices) / p.loop_total
        v = sum(uv[i].uv[1] for i in p.loop_indices) / p.loop_total
        x = min(w - 1, max(0, int((u % 1) * w))); y = min(h - 1, max(0, int((v % 1) * h)))
        cols.append(a[y, x, :3])
    return np.array(cols)

def split_faces(o, idx_set, name):
    """move as faces idx_set de o para um novo objeto chamado name"""
    sel_only([o]); bpy.ops.object.mode_set(mode='EDIT')
    bm = bmesh.from_edit_mesh(o.data); bm.faces.ensure_lookup_table()
    for f in bm.faces: f.select = f.index in idx_set
    bmesh.update_edit_mesh(o.data)
    bpy.ops.mesh.separate(type='SELECTED'); bpy.ops.object.mode_set(mode='OBJECT')
    new = [x for x in bpy.context.selected_objects if x != o][0]
    new.name = name; new.data.name = name
    # material proprio (pra tingir sem afetar o resto)
    new.data.materials[0] = new.data.materials[0].copy()
    new.data.materials[0].name = name
    return new

# glTF -> Blender: gx = bx, gy = bz, gz = -by
def g(v): return Vector((v.x, v.z, -v.y))

# 2. olhos (pintados na textura da cabeca): faces escuras na frente, metade de cima do rosto
head = P["tripo_part_0"]
fc = face_colors(head)
lum = fc @ np.array([0.3, 0.59, 0.11])
cent = [g(p.center) for p in head.data.polygons]
eyes = {}
for side, sgn in (("olho_esq", 1), ("olho_dir", -1)):
    dark = [i for i, c in enumerate(cent) if lum[i] < 0.12 and c.z > 0.12 and 0.62 < c.y < 0.85 and c.x * sgn > 0.02]
    pts = [cent[i] for i in dark]
    # centro robusto: mediana
    cx = float(np.median([p.x for p in pts])); cy = float(np.median([p.y for p in pts])); cz = float(np.median([p.z for p in pts]))
    c0 = Vector((cx, cy, cz))
    ds = sorted((p - c0).length for p in pts)
    r = ds[int(len(ds) * 0.85)] * 1.18
    region = {i for i, c in enumerate(cent) if (c - c0).length < r and c.z > 0.05}
    print("EYE", side, len(dark), tuple(round(v, 3) for v in c0), round(r, 3), len(region))
    eyes[side] = (region, c0)
all_eye = eyes["olho_esq"][0] | eyes["olho_dir"][0]
# separa os dois juntos, depois divide por lado
eo = split_faces(head, all_eye, "olhos_tmp")
sel_only([eo]); bpy.ops.object.mode_set(mode='EDIT')
bm = bmesh.from_edit_mesh(eo.data)
for f in bm.faces: f.select = f.calc_center_median().x > 0
bmesh.update_edit_mesh(eo.data)
bpy.ops.mesh.separate(type='SELECTED'); bpy.ops.object.mode_set(mode='OBJECT')
el = [x for x in bpy.context.selected_objects if x != eo][0]
el.name = el.data.name = "olho_esq"; eo.name = eo.data.name = "olho_dir"

# 3. bunda: faces claras atras e embaixo no corpo
body = P["tripo_part_1"]
fc = face_colors(body)
cent = [g(p.center) for p in body.data.polygons]
light = lambda c: c[0] > 0.55 and c[1] > 0.38 and (c[0] - c[2]) > 0.12
butt = {i for i, c in enumerate(cent) if c.z < -0.06 and 0.14 < c.y < 0.42 and light(fc[i])}
print("BUTT", len(butt), "of", len(cent))
bo = split_faces(body, butt, "bunda")

# 4. nomes, pivos
def rename(o, n): o.name = n; o.data.name = n
rename(head, "cabeca"); rename(body, "corpo"); rename(P["tripo_part_5"], "rabo")
def join(objs, n):
    sel_only(objs); bpy.ops.object.join(); o = bpy.context.view_layer.objects.active; rename(o, n); return o
# braco +X (part 2 + mao 3) e -X (part 6 + mao 4 + part 7)
be = join([P["tripo_part_2"], P["tripo_part_3"]], "braco_esq")
bd = join([P["tripo_part_6"], P["tripo_part_4"], P["tripo_part_7"]], "braco_dir")

def set_origin(o, gpt):
    bp = Vector((gpt[0], -gpt[2], gpt[1]))
    bpy.context.scene.cursor.location = bp
    sel_only([o]); bpy.ops.object.origin_set(type='ORIGIN_CURSOR')

def gbox(o):
    vs = [g(o.matrix_world @ v.co) for v in o.data.vertices]
    return Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs))), Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
for o in (be, bd):
    lo, hi = gbox(o)
    sx = lo.x if o == be else hi.x  # ombro: lado de dentro, em cima
    set_origin(o, (sx, hi.y - 0.04, (lo.z + hi.z) / 2))
lo, hi = gbox(P["rabo"] if "rabo" in P else bpy.data.objects["rabo"])
rb = bpy.data.objects["rabo"]
# base do rabo: ponto do rabo mais perto do centro da bunda
bl, bh = gbox(bo); bc = (bl + bh) / 2
vs = [g(rb.matrix_world @ v.co) for v in rb.data.vertices]
base = min(vs, key=lambda v: (v - bc).length)
set_origin(rb, (base.x, base.y, base.z))
lo, hi = gbox(head); set_origin(head, (0, lo.y + 0.03, (lo.z + hi.z) / 2))
for n in ("olho_esq", "olho_dir"):
    o = bpy.data.objects[n]; lo, hi = gbox(o); c = (lo + hi) / 2; set_origin(o, (c.x, c.y, c.z))
lo, hi = gbox(bo); set_origin(bo, tuple((lo + hi) / 2))
set_origin(body, (0, 0, 0))
# olhos filhos da cabeca
for n in ("olho_esq", "olho_dir"):
    o = bpy.data.objects[n]; mw = o.matrix_world.copy(); o.parent = head; o.matrix_world = mw
for o in bpy.context.scene.objects:
    if o.type == 'MESH':
        print("OUT", o.name, len(o.data.polygons), tuple(round(v, 3) for v in g(o.matrix_world.translation)))
# texturas menores
for img in bpy.data.images:
    if img.size[0] > 1024: img.scale(1024, 1024)
bpy.ops.export_scene.gltf(filepath=dst, export_format='GLB', export_image_format='JPEG', export_jpeg_quality=85, export_yup=True)
bpy.ops.wm.save_as_mainfile(filepath=dst.replace('.glb', '.blend'))
