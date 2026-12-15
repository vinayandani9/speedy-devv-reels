# The real fridge (downloaded model, CC-BY), lit like his product shots, under the caption band.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'blender'))
import bpy, kit
OUT = os.path.abspath(sys.argv[sys.argv.index('--') + 1])
kit.reset(samples=96); M = kit.materials(); kit.floor(M['floor'])
bpy.context.scene.view_settings.exposure = 0.0
glb = os.path.join(kit.ASSETS, 'objaverse', 'glb', '2071bda681b642218b6829b82e4fd93b.glb')
root, size = kit.append_glb(glb, 1.70, rot_z=0.0)
kit.studio('brown_photostudio_02', 0.9)
kit.camera((2.2, -3.1, 1.25), (0.0, 0.0, 0.88), lens=50, fstop=4.0, shift_y=0.125)
kit.area('key', (1.6, -2.2, 2.6), (0, 0, 0.9), 700, '#ffe6cc', 2.0)
kit.area('rim', (-1.4, 1.6, 2.4), (0, 0, 0.9), 900, '#e6eef5', 1.2)
kit.area('top', (0.3, -0.6, 3.2), (0, 0, 1.2), 250, '#ffffff', 1.5)
kit.still(OUT)
