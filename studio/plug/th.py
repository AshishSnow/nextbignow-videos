import sys; sys.argv=['scenes.py','A','x']; src=open('scenes.py').read().split("if __name__")[0]; exec(src)
reset(1080,1920,40); u=A(); u(1.30); aim(bpy.context.scene.camera,(1.0,-11.8,1.3),(.15,0,1.95),58); shot('r/th.jpg')
