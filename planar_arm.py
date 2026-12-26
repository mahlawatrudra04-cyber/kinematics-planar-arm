import numpy as np
import matplotlib.pyplot as plt
L1=5.0
L2=4.0
poses=[(30,45),(110,-60),(0,90)]
def forward_kinematics(L1,L2,theta1_deg,theta2_deg):
    t1=np.radians(theta1_deg)
    t2=np.radians(theta2_deg)
    x0,y0=0,0
    x1=L1*np.cos(t1)
    y1=L1*np.sin(t1)
    x2=x1+L2*np.cos(t1+t2)
    y2=y1+L2*np.sin(t1+t2)
    return [x0,x1,x2],[y0,y1,y2]
fig,axes=plt.subplots(1,3,figsize=(15,5))
for i,(t1,t2) in enumerate(poses):
    xs,ys=forward_kinematics(L1,L2,t1,t2)
    print(f'Tip position:({xs[-1]:.2f},{ys[-1]:.2f}')
    ax=axes[i]
    ax.plot(xs,ys,'-o',linewidth=3,markersize=8,color='tab:blue')
    ax.plot(xs[0],ys[0],'ko',markersize=10,label='Base')
    ax.plot(xs[-1],ys[-1],'ro',markersize=10,label=f'Tip({xs[-1]:.2f},{ys[-1]:.2f})')
    ax.set_title(f'Pose{i+1}:θ1={t1},θ2={t2}')
    ax.set_xlim(-(L1+L2+1),L1+L2+1)
    ax.set_ylim(-(L1+L2+1),L1+L2+1)
    ax.set_aspect('equal')
    ax.grid(True)
    ax.legend()
plt.tight_layout()
plt.savefig('planar_arm_poses.png',dpi=150)
plt.show()