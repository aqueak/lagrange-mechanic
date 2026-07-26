import numpy as np
from scipy.integrate import solve_ivp

import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import matplotlib.animation as animation


g = 9.81
ell = 1

theta0=np.deg2rad(30)
theata_dot0=0

def pendulum_ODE(t,y):
    return (y[1], -g*np.sin(y[0])/ell)

sol=solve_ivp(pendulum_ODE, [0,5], (theta0,theata_dot0),
              t_eval=np.linspace(0,5,30*5))

theta = sol.y[0]
theta_dot = sol.y[1]
t = sol.t


theta_deg = np.rad2deg(sol.y[0])
theta_dot_deg = np.rad2deg(sol.y[1])

np.savetxt('pend.csv',np.transpose([theta_deg, theta_dot_deg]), delimiter=',')

plt.plot(t, theta_deg, 'r', lw=2, label=r'$\theta$')
plt.plot(t, theta_dot_deg, 'b', lw=2, label=r'$\dot \theta$')
plt.title('Simple Pendulum')
plt.legend()
plt.xlabel('Time (seconds)')
plt.ylabel(r'$\theta$ (deg), $\dot \theta$ (deg/s)')
plt.grid()
plt.show()


fig, ax = plt.subplots()

theta_curve, = ax.plot(t[0], theta_deg[0], 'r')
theta_dot_curve, = ax.plot(t[0], theta_dot_deg[0], 'b')

ax.set_title('Simple Pendulum: Angular Position, Velocity vs Time')
ax.set_xlim(0,5)
ax.set_ylim(-100, 100)
ax.set_xlabel('Time (seconds)')
ax.set_ylabel(r'$\theta$ / $\dot{\theta}$ (deg/s)')
ax.legend([r'$\theta$', r'$\dot{\theta}$'])
ax.grid()

def animate(i):
    theta_curve.set_data(t[:i+1], theta_deg[:i+1])
    theta_dot_curve.set_data(t[:i+1], theta_dot_deg[:i+1])
    
    
ani = animation.FuncAnimation(fig, animate, frames=len(t))
ffmpeg_writer = animation.FFMpegFileWriter(fps=30)
ani.save('time_domain.mp4', writer=ffmpeg_writer)


plt.plot(theta_deg, theta_dot_deg, 'b')
plt.title('Simple Pendulum: Phase Diagram')
plt.xlabel(r'$\theate$ (deg)')
plt.ylabel(r'$\dot \theta (deg/s)$')
plt.grid()
plt.show()
    
fig, ax = plt.subplots()

phase_curve, = ax.plot(theta_deg[0], theta_dot_deg[0], 'b')
phase_dot, = ax.plot(theta_deg[0], theta_dot_deg[0], 'ro')

ax.set_title('Simple Pendulum: Phase Diagram')
ax.set_xlim(-35, 35)
ax.set_ylim(-100, 100)
ax.set_xlabel(r'$\theta$ (deg)')
ax.set_ylabel(r'$\dot \theta$ (deg/s)')
ax.grid()

def animate(i):
    phase_curve.set_data(theta_deg[:i+1], theta_dot_deg[:i+1])
    phase_dot.set_data(theta_deg[i], theta_dot_deg[i])
    
    
ani = animation.FuncAnimation(fig, animate, frames=len(t))
ffmpeg_writer = animation.FFMpegWriter(fps=30)
ani.save('phase_diagram.mp4', writer=ffmpeg_writer)


def pend_pos(theta):
    return (ell *np.sin(theta), -ell*np.cos(theta))


fig = plt.figure()
ax = fig.add_subplot(ascpect='equal')
ax.set_xlim(-1,1)
ax.set_ylim(-1.25,1.25)
ax.grid()

x0,y0=pend_pos(theta0)
line, = ax.plot([0, x0], [0,y0], lw=2, c='k')
circle = ax.add_patch(plt.Circle(pend_pos(theta0),0.05,fc='r',zorder=3))


def animate(i):
    x,y=pend_pos(theta[i])
    line.set_data([0,x],[0,y])
    circle.set_center((x,y))
    
    
ani=animation.FuncAnimation(fig, animate, frames=len(t))
ffmpeg_writer = animation.FFMpegWriter(fps=30)
ani.save('pend.mp4',writer=ffmpeg_writer)
