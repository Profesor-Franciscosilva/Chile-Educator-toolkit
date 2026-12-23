import bpy, pathlib
b=bpy
b.ops.wm.read_factory_settings(use_empty=True)
path=pathlib.Path(__file__).resolve().parent
def pieza(name,r,h,z,color,alpha=1):
 b.ops.mesh.primitive_cylinder_add(vertices=96,radius=r,depth=h,location=(0,0,z))
 o=b.context.object
 o.name=name
 mat=b.data.materials.new(name)
 mat.diffuse_color=(*color,alpha)
 mat.use_nodes=True
 shader=mat.node_tree.nodes['Principled BSDF']
 shader.inputs['Base Color'].default_value=(*color,1)
 shader.inputs['Alpha'].default_value=alpha
 shader.inputs['Metallic'].default_value=.18
 if alpha<1:mat.surface_render_method='BLENDED'
 o.data.materials.append(mat)
 edge=o.modifiers.new('Borde','BEVEL');edge.width=min(.035,h/5);edge.segments=3
for row in [('Base',1.26,.22,-.11,(.02,.1,.17)),('Camara',1.04,3.3,1.65,(.3,.8,1),.16),('Gas',1,3,1.5,(.03,.63,.65),.26),('Embolo',1,.2,3.1,(.96,.27,.04)),('Varilla',.16,2.65,4.525,(.28,.39,.46)),('Mango',.68,.15,5.925,(.04,.17,.22))]:pieza(*row)
for i in range(1,7):
 b.ops.mesh.primitive_torus_add(major_radius=1.046,minor_radius=.012,location=(0,0,i/2))
 b.context.object.name='Marca'+str(i*10)
b.ops.wm.save_as_mainfile(filepath=str(path/'Piston.blend'))
b.ops.export_scene.gltf(filepath=str(path/'Piston.glb'),export_apply=True)
