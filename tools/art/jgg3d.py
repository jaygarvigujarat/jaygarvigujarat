"""Small helper library: original, computer-rendered pictures for news stories (Blender Cycles; pip install bpy).
Usage: python3 scenes_file.py OUTDIR [scene names]   Each scene is a function decorated with @scene."""
import bpy, math, random, sys, os, time, warnings
import numpy as np
from mathutils import Vector
warnings.filterwarnings("ignore")
SC = {}
def scene(f): SC[f.__name__.replace("_", "-")] = f; return f
def lin(h):
    if not isinstance(h, str): return (*h, 1)
    h = h.lstrip("#"); h = "".join(q*2 for q in h) if len(h) == 3 else h
    v = [int(h.lstrip("#")[i:i+2], 16)/255 for i in (0, 2, 4)]
    return (*[c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4 for c in v], 1)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); random.seed(7); np.random.seed(7)
def M(c="#cccccc", r=.5, m=0, c2=None, ns=5, bump=0, bs=40, emit=0, trans=0, ior=1.45, coat=0, sss=0, wood=False, disp=0, stretch=None, alpha=1):
    """material: c colour, c2 second colour mixed by noise of scale ns, bump strength, bs bump scale, trans glass"""
    t = bpy.data.materials.new("m"); t.use_nodes = True; N = t.node_tree.nodes; L = t.node_tree.links; p = N["Principled BSDF"]; I = p.inputs
    I["Base Color"].default_value = lin(c); I["Roughness"].default_value = r; I["Metallic"].default_value = m; I["IOR"].default_value = ior
    I["Transmission Weight"].default_value = trans; I["Coat Weight"].default_value = coat; I["Transmission Dispersion Scale"].default_value = disp
    I["Alpha"].default_value = alpha
    if sss: I["Subsurface Weight"].default_value = sss; I["Subsurface Radius"].default_value = (.1, .05, .02)
    if emit: I["Emission Color"].default_value = lin(c); I["Emission Strength"].default_value = emit
    if c2 or bump:
        co = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); L.new(co.outputs["Object"], mp.inputs[0])
        if wood: mp.inputs["Scale"].default_value = (1, 12, 12)
        if stretch: mp.inputs["Scale"].default_value = stretch
    if c2:
        n = N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = ns; n.inputs["Detail"].default_value = 8; L.new(mp.outputs[0], n.inputs["Vector"])
        q = N.new("ShaderNodeValToRGB"); q.color_ramp.elements[0].position = .35; q.color_ramp.elements[1].position = .65
        q.color_ramp.elements[0].color = lin(c); q.color_ramp.elements[1].color = lin(c2); L.new(n.outputs[0], q.inputs[0]); L.new(q.outputs[0], I["Base Color"])
    if bump:
        n = N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = bs; n.inputs["Detail"].default_value = 6; L.new(mp.outputs[0], n.inputs["Vector"])
        b = N.new("ShaderNodeBump"); b.inputs["Strength"].default_value = bump; b.inputs["Distance"].default_value = .05; L.new(n.outputs[0], b.inputs["Height"]); L.new(b.outputs[0], I["Normal"])
    return t
def fin(o, mat, bev=0, smooth=False, rot=(0, 0, 0)):
    o.rotation_euler = [math.radians(a) for a in rot]
    if mat: o.data.materials.append(mat)
    if bev:
        b = o.modifiers.new("b", "BEVEL"); b.width = bev; b.segments = 3; b.limit_method = "ANGLE"
    if smooth or bev:
        for p in o.data.polygons: p.use_smooth = True
        if bev or smooth == "a":
            w = o.modifiers.new("n", "WEIGHTED_NORMAL"); w.keep_sharp = True
    return o
def box(x, y, z, sx, sy, sz, mat, bev=.01, rot=(0, 0, 0)):
    """centre x,y; z is the bottom; sizes are full lengths"""
    a, b, c = sx/2, sy/2, sz/2; V = [(i*a, j*b, k*c) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
    o = mesh(V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], None, loc=(x, y, z+c)); return fin(o, mat, bev, rot=rot)
def cyl(x, y, z, r, h, mat, bev=0, rot=(0, 0, 0), r2=None, n=64):
    bpy.ops.mesh.primitive_cone_add(vertices=n, radius1=r, radius2=r if r2 is None else r2, depth=h, location=(x, y, z+h/2)); o = bpy.context.object
    for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4 and n > 12
    o.rotation_euler = [math.radians(a) for a in rot]; o.data.materials.append(mat)
    if bev: b = o.modifiers.new("b", "BEVEL"); b.width = bev; b.segments = 3; b.limit_method = "ANGLE"; b.harden_normals = False
    return o
def rod(a, b, r, mat, n=20):
    a, b = Vector(a), Vector(b); d = b-a
    bpy.ops.mesh.primitive_cylinder_add(vertices=n, radius=r, depth=d.length, location=(a+b)/2); o = bpy.context.object
    o.rotation_mode = "QUATERNION"; o.rotation_quaternion = d.to_track_quat("Z", "Y"); o.data.materials.append(mat)
    for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4
    return o
def sph(x, y, z, r, mat, sc=(1, 1, 1), seg=48, rot=(0, 0, 0)):
    n = max(3, seg//2); P = [(math.sin(math.pi*i/n), -math.cos(math.pi*i/n)) for i in range(n+1)]; o = lathe(P, x, y, z, None, seg, rot=rot); o.scale = [r*q for q in sc]; o.data.materials.append(mat); return o
def tor(x, y, z, R, r, mat, rot=(0, 0, 0), sc=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=96, minor_segments=24, location=(x, y, z)); o = bpy.context.object; o.scale = sc
    return fin(o, mat, smooth=True, rot=rot)
def mesh(V, F, mat, smooth=False, loc=(0, 0, 0), rot=(0, 0, 0)):
    m = bpy.data.meshes.new("m"); m.from_pydata([tuple(map(float, v)) for v in V], [], [tuple(map(int, f)) for f in F]); m.update()
    o = bpy.data.objects.new("o", m); bpy.context.collection.objects.link(o); o.location = loc; return fin(o, mat, smooth=smooth, rot=rot)
def lathe(prof, x, y, z, mat, n=72, sc=(1, 1, 1), rot=(0, 0, 0)):
    """turn profile [(radius, height)…] round the z axis"""
    V = [(r*math.cos(2*math.pi*i/n), r*math.sin(2*math.pi*i/n), h) for r, h in prof for i in range(n)]
    F = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]
    o = mesh(V, F, mat, True, (x, y, z), rot); o.scale = sc
    if mat and mat.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value:
        import bmesh; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b, verts=b.verts, dist=1e-5); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free()
    return o
def prism(pts, y, th, mat, bev=0, loc=(0, 0, 0), rot=(0, 0, 0)):
    """extrude an x-z outline along y"""
    n = len(pts); V = [(p[0], y, p[1]) for p in pts]+[(p[0], y+th, p[1]) for p in pts]
    F = [tuple(range(n)), tuple(range(2*n-1, n-1, -1))]+[(i, i+n, (i+1) % n+n, (i+1) % n) for i in range(n)]
    o = mesh(V, F, mat, loc=loc, rot=rot); o.data.update()
    import bmesh; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free()
    if bev: q = o.modifiers.new("b", "BEVEL"); q.width = bev; q.segments = 2; q.limit_method = "ANGLE"
    return o
def noise2(X, Y, oct=5, seed=1, ridge=False):
    r = np.random.RandomState(seed); Z = np.zeros_like(X, float); a = 1.
    for k in range(oct):
        f = 2.**k; g = r.rand(128, 128); x = X*f % 127; y = Y*f % 127; i = x.astype(int); j = y.astype(int); u = x-i; v = y-j; u = u*u*(3-2*u); v = v*v*(3-2*v); i2 = (i+1) % 127; j2 = (j+1) % 127
        n = (g[i, j]*(1-u)+g[i2, j]*u)*(1-v)+(g[i, j2]*(1-u)+g[i2, j2]*u)*v
        Z += a*((1-abs(2*n-1))**2 if ridge else n*2-1); a *= .5
    return Z
def land(size, n, fz, mat, loc=(0, 0, 0)):
    """ground of size×size with height function fz(X,Y)"""
    x = np.linspace(-size/2, size/2, n); X, Y = np.meshgrid(x, x, indexing="ij"); Z = fz(X, Y)
    V = np.stack([X, Y, Z], -1).reshape(-1, 3); i = np.arange(n-1)[:, None]*n+np.arange(n-1)[None]; i = i.ravel()
    return mesh(V, np.stack([i, i+n, i+n+1, i+1], 1), mat, True, loc)
def flat(mat, s=400, z=0):
    bpy.ops.mesh.primitive_plane_add(size=s, location=(0, 0, z)); return fin(bpy.context.object, mat)
def sea(c="#0b3a4a", amp=.12, scale=.5, size=160, n=500, z=0, r=.06):
    return land(size, n, lambda X, Y: amp*noise2(X*scale+90, Y*scale*1.6+90, 5, 3), M(c, r, ior=1.33, bump=.25, bs=3), (0, 0, z))
def blades(fpos, count, h, w, mat, lean=.35):
    """count grass blades; fpos(n) returns n×3 positions"""
    P = np.asarray(fpos(count)); n = len(P); a = np.random.rand(n)*6.283; H = h*(.6+.7*np.random.rand(n)); d = np.stack([np.cos(a), np.sin(a), 0*a], 1); s = np.stack([-np.sin(a), np.cos(a), 0*a], 1)
    up = np.array([0, 0, 1.]); l = lean*np.random.rand(n)[:, None]
    V = np.stack([P-s*w, P+s*w, P+up*H[:, None]*.55+d*H[:, None]*l*.35+s*w*.7, P+up*H[:, None]*.55+d*H[:, None]*l*.35-s*w*.7, P+up*H[:, None]*.95+d*H[:, None]*l], 1).reshape(-1, 3)
    m = bpy.data.meshes.new("g"); k = np.arange(n)*5; F = np.concatenate([np.stack([k, k+1, k+2, k+3], 1).tolist(), []]) if 0 else None
    fs = [f for q in k for f in ((q, q+1, q+2, q+3), (q+3, q+2, q+4))]; return mesh(V, fs, mat)
def area(x0, x1, y0, y1, fz=None):
    def f(n):
        p = np.random.rand(n, 3); p[:, 0] = x0+(x1-x0)*p[:, 0]; p[:, 1] = y0+(y1-y0)*p[:, 1]; p[:, 2] = 0 if fz is None else fz(p[:, 0], p[:, 1]); return p
    return f
def leafball(x, y, z, r, count, size, mat, sc=(1, 1, .8)):
    d = np.random.normal(size=(count, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; R = r*(.55+.45*np.random.rand(count)**.5); P = d*R[:, None]*np.array(sc)+np.array([x, y, z])
    u = np.random.normal(size=(count, 3)); u /= np.linalg.norm(u, axis=1)[:, None]; v = np.cross(u, np.random.normal(size=(count, 3))); v /= np.linalg.norm(v, axis=1)[:, None]
    V = np.stack([P-u*size, P+v*size*.45, P+u*size, P-v*size*.45], 1).reshape(-1, 3); k = np.arange(count)*4
    return mesh(V, np.stack([k, k+1, k+2, k+3], 1), mat)
LEAF = lambda c="#3d6b22", c2="#6b8f35": M(c, .55, c2=c2, ns=1.5, sss=0)
def tree(x, y, z=0, h=5, mat=None, bark=None, dens=5000):
    mat = mat or LEAF(); bark = bark or M("#5a4330", .9, c2="#3b2c20", bump=.6, bs=12)
    cyl(x, y, z, h*.035, h*.55, bark, r2=h*.02, n=14)
    for i in range(6):
        a = i*1.05+random.random(); q = h*(.18+.08*random.random()); rod((x, y, z+h*.42), (x+q*math.cos(a), y+q*math.sin(a), z+h*(.6+.12*random.random())), h*.011, bark, 8)
        leafball(x+q*math.cos(a), y+q*math.sin(a), z+h*(.64+.14*random.random()), h*.2, dens//7, h*.018, mat)
    leafball(x, y, z+h*.8, h*.22, dens//7, h*.018, mat)
def pine(x, y, z, h, mat, snow=None):
    cyl(x, y, z, h*.025, h*.3, M("#3a2a1d", .9), n=8)
    for i in range(7):
        t = i/7; cyl(x, y, z+h*(.14+.12*i), h*(.2-.025*i), h*.2, mat, r2=h*.02*(1-t), n=11, rot=(0, 0, i*23))
        if snow: cyl(x, y, z+h*(.152+.12*i), h*(.19-.025*i)*.93, h*.2, snow, r2=0, n=11, rot=(0, 0, i*23))
def rock(x, y, z, r, mat, seed=1, sc=(1, 1, .7)):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=1, location=(x, y, z)); o = bpy.context.object; rs = np.random.RandomState(seed); D = rs.normal(size=(9, 3)); D /= np.linalg.norm(D, axis=1)[:, None]; T = .62+.3*rs.rand(9)
    for v in o.data.vertices:
        p = np.array(v.co)
        for d, t in zip(D, T):
            q = p@d
            if q > t: p = p-d*(q-t)
        v.co = p*r*np.array(sc)
    return fin(o, mat, bev=0, smooth="a" if 0 else False)
def text(s, x, y, z, size, mat, rot=(90, 0, 0), ext=.01, align="CENTER", font=None):
    bpy.ops.object.text_add(location=(x, y, z), rotation=[math.radians(a) for a in rot]); o = bpy.context.object; o.data.body = s; o.data.size = size; o.data.extrude = ext; o.data.align_x = align; o.data.align_y = "CENTER"
    if font: o.data.font = bpy.data.fonts.load(font)
    o.data.materials.append(mat); return o
def sky(el=35, az=140, strength=.12, clouds=.0, dust=1.2, sun=True, tint=None):
    """daylight; el sun height in degrees, az 0 = light from the camera's far side (y+), 180 = behind the camera"""
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; N = w.node_tree.nodes; L = w.node_tree.links; bg = N["Background"]
    k = N.new("ShaderNodeTexSky"); k.sky_type = "MULTIPLE_SCATTERING"; k.sun_elevation = math.radians(el); k.sun_rotation = math.radians(az); k.aerosol_density = dust; k.sun_disc = sun; k.sun_size = math.radians(1.2); k.sun_intensity = .5
    out = k.outputs[0]
    if clouds:
        g = N.new("ShaderNodeTexCoord"); s = N.new("ShaderNodeSeparateXYZ"); L.new(g.outputs["Generated"], s.inputs[0]); c = N.new("ShaderNodeCombineXYZ")
        ad = N.new("ShaderNodeMath"); ad.operation = "ADD"; ad.inputs[1].default_value = .12; L.new(s.outputs[2], ad.inputs[0])
        for i in (0, 1):
            d = N.new("ShaderNodeMath"); d.operation = "DIVIDE"; L.new(s.outputs[i], d.inputs[0]); L.new(ad.outputs[0], d.inputs[1]); L.new(d.outputs[0], c.inputs[i])
        n = N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 1.3; n.inputs["Detail"].default_value = 11; n.inputs["Roughness"].default_value = .58; L.new(c.outputs[0], n.inputs["Vector"])
        r = N.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = .62-.3*clouds; r.color_ramp.elements[1].position = .8-.2*clouds; L.new(n.outputs[0], r.inputs[0])
        hz = N.new("ShaderNodeMapRange"); hz.inputs[1].default_value = 0; hz.inputs[2].default_value = .12; L.new(s.outputs[2], hz.inputs[0]); mu = N.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; L.new(r.outputs[0], mu.inputs[0]); L.new(hz.outputs[0], mu.inputs[1])
        mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; L.new(mu.outputs[0], mx.inputs[0]); L.new(out, mx.inputs[6]); b = 1/strength*.75*max(.12, min(1, el/25)); mx.inputs[7].default_value = (b, b*(.8+.2*min(1, el/20)), b*(.65+.35*min(1, el/20)), 1); out = mx.outputs[2]
    L.new(out, bg.inputs[0]); bg.inputs[1].default_value = strength
def plain(c="#101820", s=1):
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes["Background"]; b.inputs[0].default_value = lin(c); b.inputs[1].default_value = s
def lamp(x, y, z, power, size=1., c="#ffffff", to=(0, 0, 0)):
    l = bpy.data.lights.new("l", "AREA"); l.energy = power; l.size = size; l.color = lin(c)[:3]; o = bpy.data.objects.new("l", l); bpy.context.collection.objects.link(o); o.location = (x, y, z); o.rotation_euler = (Vector(to)-Vector((x, y, z))).to_track_quat("-Z", "Y").to_euler(); o.visible_camera = False; return o
def bulb(x, y, z, power, c="#ffb060", r=.03):
    l = bpy.data.lights.new("l", "POINT"); l.energy = power; l.shadow_soft_size = r; l.color = lin(c)[:3]; o = bpy.data.objects.new("l", l); bpy.context.collection.objects.link(o); o.location = (x, y, z); return o
def cam(loc, to, lens=45, f=None, focus=None):
    c = bpy.data.cameras.new("c"); o = bpy.data.objects.new("c", c); bpy.context.collection.objects.link(o); bpy.context.scene.camera = o; o.location = loc; o.rotation_euler = (Vector(to)-Vector(loc)).to_track_quat("-Z", "Y").to_euler(); c.lens = lens; c.clip_end = 5000
    if f: c.dof.use_dof = True; c.dof.aperture_fstop = f; c.dof.focus_distance = (Vector(focus or to)-Vector(loc)).length
def fog(d=.01, c="#cfd8e0", s=200, h=40):
    m = bpy.data.materials.new("f"); m.use_nodes = True; N = m.node_tree.nodes; N.clear(); o = N.new("ShaderNodeOutputMaterial"); v = N.new("ShaderNodeVolumePrincipled"); v.inputs["Density"].default_value = d; v.inputs["Color"].default_value = lin(c); m.node_tree.links.new(v.outputs[0], o.inputs["Volume"]); return box(0, 0, -5, s, s, h, m, 0)
def desk(c="#6b4426", c2="#3f2613"):
    """wooden table top with soft window light, for still-life scenes in metres×10 (objects about 0.5 to 3 units)"""
    flat(M(c, .38, c2=c2, ns=1.6, bump=.12, bs=6, wood=True), 60); box(0, 14, -1, 60, .2, 20, M("#8a8f94", .9, c2="#6f757b", ns=.3), 0)
    plain("#dfe8f2", .35); lamp(-6, 3, 7, 900, 4, "#fff1dc"); lamp(7, -4, 6, 250, 5, "#dbe8ff")
WHITE = lambda: M("#f1efe9", .6)
def wood(c="#7a5230", c2="#4c2f19"): return M(c, .5, c2=c2, ns=2.5, bump=.2, bs=8, wood=True)
GOLD = lambda r=.22: M("#e8b04a", r, 1); STEEL = lambda r=.28: M("#c6c9cc", r, 1); BRASS = lambda: M("#c9983f", .3, 1, bump=.05, bs=10)
def diya(x, y, z=0, s=1., on=True):
    lathe([(0, 0), (.22*s, .01*s), (.36*s, .12*s), (.42*s, .24*s), (.40*s, .25*s), (.33*s, .14*s), (.0, .09*s)], x, y, z, M("#a8542c", .75, c2="#8a3f1e", bump=.2, bs=20))
    cyl(x, y, z+.15*s, .355*s, .02*s, M("#c98a1e", .05, trans=.6))
    if on:
        lathe([(0, 0), (.03*s, .03*s), (.055*s, .09*s), (.045*s, .16*s), (.02*s, .25*s), (0, .31*s)], x-.3*s, y-.1*s, z+.22*s, M("#ffb347", 1, emit=14)); bulb(x-.3*s, y-.1*s, z+.4*s, 14*s*s, "#ff9a3c", .05*s)
def coin(x, y, z, mat, r=.3, h=.05, rot=(0, 0, 0), sym="₹"):
    o = cyl(x, y, z, r, h, mat, .008, rot)
    if rot[0] == 0 and rot[1] == 0: tor(x, y, z+h, r*.88, r*.035, mat)
    return o
def paper(x, y, z, w, h, rot=0, lines=14, head=True, n=1):
    for i in range(n): box(x+random.uniform(-.01, .01), y, z+i*.012, w, h, .01, M("#f4f1e8", .8), 0, (0, 0, rot+random.uniform(-.6, .6)))
    ink = M("#3a3f4a", .9); c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot)); top = z+n*.012
    for i in range(lines):
        v = h/2-h*.12-i*(h*.8/lines); L = w*.76*(1 if (i+1) % 5 else .55)
        if head and i == 0: L = w*.4
        u = -w*.38+L/2; box(x+u*c-v*s, y+u*s+v*c, top, L, h*(.02 if head and i == 0 else .009), .0015, ink, 0, (0, 0, rot))
def render(path, spp=72, w=960, h=540, exp=0., look=None):
    s = bpy.context.scene; s.render.engine = "CYCLES"; c = s.cycles; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.use_denoising = True; c.max_bounces = 24; c.diffuse_bounces = 4; c.glossy_bounces = 5; c.transmission_bounces = 24; c.transparent_max_bounces = 16; c.volume_bounces = 0; c.sample_clamp_indirect = 4; c.caustics_reflective = False
    s.render.resolution_x = w; s.render.resolution_y = h; s.render.image_settings.file_format = "JPEG"; s.render.image_settings.quality = 86; s.render.filepath = path
    try: s.view_settings.view_transform = "AgX"; s.view_settings.look = look or "AgX - Medium High Contrast"
    except Exception as e:
        try: s.view_settings.view_transform = "Filmic"
        except Exception: pass
    s.view_settings.exposure = exp; bpy.ops.render.render(write_still=True)
def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); names = sys.argv[2:] or [n for n in SC if SC[n].__module__ == "__main__"]; q = int(os.environ.get("SPP", 72)); W = int(os.environ.get("W", 960))
    for n in names:
        t = time.time()
        try: reset(); e = SC[n]() or 0; render(f"{out}/{n}.jpg", q, W, W*9//16, e); print("OK", n, round(time.time()-t), flush=True)
        except Exception as x: import traceback; print("FAILED", n, traceback.format_exc()[-500:], flush=True)
