#++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
#
# Details:  Skateboarder on a halfpipe doing a 360 backflip air (planar model)
#           - halfpipe: flat bottom, two circular transitions with vertical
#             extensions and decks, as a contact curve of straight segments
#           - skater + board: one 2D rigid body with two wheels (circles),
#             contact via ObjectContactCurveCircles (frictionless = free rolling)
#           - trick: when the skater flies above the coping, a controlled torque
#             (the skater's "body English") spins him one full turn in the air
#
#++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

import exudyn as exu
from exudyn.utilities import * # includes itemInterface, rigidBodyUtilities and graphics
import exudyn.graphics as graphics
import numpy as np
import matplotlib.pyplot as plt

#++++++++++++++++++++++++++++++++++++++++++++++++++
# define behavior of script
useRenderer = True          # [-] show the simulation in the renderer
simulateInRealtime = True   # [-] slow down the simulation to real time (only with renderer)
showPlots = True            # [-] plot angle and height after the simulation

T = 8                       # [s] simulated time
h = 2.5e-4                  # [s] step size

SC = exu.SystemContainer()
mbs = SC.AddSystem()

#++++++++++++++++++++++++++++++++++++++++++++++++++
# halfpipe geometry (bottom at y = 0)
R = 3.0                     # [m] radius of the transitions
F = 4.0                     # [m] length of the flat bottom
V = 1.5                     # [m] vertical extension above the transitions ("vert"), long enough to settle before takeoff
D = 2.0                     # [m] length of the decks
H = R + V                   # [m] height of the coping
xR = F/2 + R                # [m] x of the right wall
g = 9.81                    # [m/s^2]

def Arc(center, angle0, angle1, n):
    return [[center[0] + R*np.cos(a), center[1] + R*np.sin(a)] for a in np.linspace(angle0, angle1, n)]

# surface points from the right deck to the left deck: walking this way, the free space (exterior) is on the right
nArc = 46   # 2 degrees per segment
surface = [[xR + D, H], [xR, H]]                              # right deck
surface += Arc([F/2, R], 0, -np.pi/2, nArc)                   # right transition (starts at the bottom of the vert)
surface += Arc([-F/2, R], -np.pi/2, -np.pi, nArc)             # left transition
surface += [[-xR, H], [-xR - D, H]]                           # left vert and deck
surface = np.array(surface)
surface = surface[np.r_[True, np.linalg.norm(np.diff(surface, axis=0), axis=1) > 1e-10]] # remove double points

segmentsData = np.hstack([surface[:-1], surface[1:]])         # rows [x0, y0, x1, y1]

# graphics of the halfpipe: the riding surface as quads, 2 m wide in z, and a red line at the front edge
rampGraphics = [graphics.Quad([[x0, y0, 1], [x1, y1, 1], [x1, y1, -1], [x0, y0, -1]],
                              color=graphics.color.lightgrey if i % 2 else graphics.color.grey)
                for i, (x0, y0, x1, y1) in enumerate(segmentsData)]

oGround = mbs.CreateGround(graphicsDataList=rampGraphics +
                           [graphics.Lines([[x, y, 1.0] for x, y in surface], color=graphics.color.red)])
mGround = mbs.AddMarker(MarkerBodyRigid(bodyNumber=oGround))

#++++++++++++++++++++++++++++++++++++++++++++++++++
# skater + board as one 2D rigid body; reference point = middle of the deck (board)
rWheel = 0.03               # [m] wheel radius
hTruck = 0.07               # [m] wheel center below the board
xWheel = 0.30               # [m] half wheel base
mass = 73                   # [kg] skater 70 kg + board 3 kg
yCOM = 0.85                 # [m] center of mass above the board
J_COM = 14                  # [kg m^2] rotational inertia about the COM (stretched-out body ~ 18, crouched less)
J_ref = J_COM + mass*yCOM**2    # [kg m^2] inertia about the reference point (Steiner)

# stick-figure skater (local coordinates, y = up from the board)
skaterGraphics = [
    graphics.Brick(centerPoint=[0, 0, 0], size=[0.8, 0.02, 0.22], color=graphics.color.brown),        # deck
    graphics.Cylinder(pAxis=[-xWheel, -hTruck, -0.1], vAxis=[0, 0, 0.2], radius=rWheel, color=graphics.color.yellow, nTiles=16),
    graphics.Cylinder(pAxis=[ xWheel, -hTruck, -0.1], vAxis=[0, 0, 0.2], radius=rWheel, color=graphics.color.yellow, nTiles=16),
    graphics.Brick(centerPoint=[-xWheel, -0.04, 0], size=[0.05, 0.06, 0.16], color=graphics.color.grey), # trucks
    graphics.Brick(centerPoint=[ xWheel, -0.04, 0], size=[0.05, 0.06, 0.16], color=graphics.color.grey),
    graphics.Brick(centerPoint=[-0.12, 0.42, 0], size=[0.09, 0.82, 0.12], color=graphics.color.blue),    # legs
    graphics.Brick(centerPoint=[ 0.12, 0.42, 0], size=[0.09, 0.82, 0.12], color=graphics.color.blue),
    graphics.Brick(centerPoint=[0, 1.12, 0], size=[0.36, 0.6, 0.2], color=graphics.color.red),          # torso
    graphics.Brick(centerPoint=[0, 1.3, 0], size=[0.95, 0.08, 0.08], color=graphics.color.red),         # arms out
    graphics.Sphere(point=[0, 1.58, 0], radius=0.13, color=graphics.color.orange, nTiles=16),            # head
]

# start at the bottom center, already pumped up to speed v0 to the right
v0 = 11.0                   # [m/s]
nSkater = mbs.AddNode(NodeRigidBody2D(referenceCoordinates=[0, rWheel + hTruck + 1e-3, 0],
                                      initialVelocities=[v0, 0, 0]))
oSkater = mbs.AddObject(ObjectRigidBody2D(nodeNumber=nSkater, mass=mass, inertia=J_ref, centerOfMass=[0, yCOM],
                                          visualization=VObjectRigidBody2D(graphicsData=skaterGraphics)))

mSkater = mbs.AddMarker(MarkerBodyRigid(bodyNumber=oSkater))
mbs.AddLoad(LoadMassProportional(markerNumber=mbs.AddMarker(MarkerBodyMass(bodyNumber=oSkater)), loadVector=[0, -g, 0]))

# wheels: markers at the wheel centers
mWheels = [mbs.AddMarker(MarkerBodyRigid(bodyNumber=oSkater, localPosition=[x, -hTruck, 0])) for x in [-xWheel, xWheel]]

#++++++++++++++++++++++++++++++++++++++++++++++++++
# contact wheels <-> halfpipe; no friction: the rigid wheels slide, which is the same as free rolling
nRegions = 2
nData = mbs.AddNode(NodeGenericData(initialCoordinates=[-1]*(2*nRegions*len(mWheels)),
                                    numberOfDataCoordinates=2*nRegions*len(mWheels)))
mbs.AddObject(ObjectContactCurveCircles(markerNumbers=[mGround] + mWheels, nodeNumber=nData,
                                        circlesRadii=[rWheel]*len(mWheels),
                                        segmentsData=exu.MatrixContainer(segmentsData),
                                        contactStiffness=1e7, contactDamping=1e4, contactModel=2,
                                        maximumContactRegions=nRegions,
                                        visualization=VObjectContactCurveCircles(show=False)))

#++++++++++++++++++++++++++++++++++++++++++++++++++
# the trick: torque that spins the skater one full turn while he is above the coping
lTorque = mbs.AddLoad(LoadTorqueVector(markerNumber=mSkater, loadVector=[0, 0, 0]))

kSpin = J_COM*20**2         # [Nm/rad] stiffness of the spin controller (~20 rad/s)
dSpin = 2*J_COM*20          # [Nms/rad] damping of the spin controller
yTakeoff = H + 0.1          # [m] COM height above which the skater is "in the air"
trick = {'airborne': False}

kBalance = J_COM*25**2      # [Nm/rad] stiffness of the balance controller on the ramp (~25 rad/s)
dBalance = 2*J_COM*25       # [Nms/rad] damping of the balance controller

def SurfaceAngle(x, y, vx, vy):
    """angle of the halfpipe surface below the board at (x, y), and its rate of change for the velocity (vx, vy)"""
    if y >= R:                                    # on the vert
        return (np.pi/2 if x > 0 else -np.pi/2), 0
    if abs(x) <= F/2:                             # on the flat bottom
        return 0, 0
    cx = F/2 if x > 0 else -F/2                   # center of the transition
    rx, ry = x - cx, y - R
    a = np.arctan2(ry, rx)                        # right: -90..0 deg, left: -90..-180 deg
    if a > np.pi/2: a -= 2*np.pi
    return a + np.pi/2, (rx*vy - ry*vx)/(rx**2 + ry**2)

def PreStepTrick(mbs, t):
    q = np.array(mbs.GetNodeOutput(nSkater, exu.OutputVariableType.Coordinates)) + mbs.GetNodeParameter(nSkater, 'referenceCoordinates')
    qt = mbs.GetNodeOutput(nSkater, exu.OutputVariableType.Coordinates_t)
    phi, omega = q[2], qt[2]
    yC = q[1] + yCOM*np.cos(phi)                 # height of the COM
    vyC = qt[1] - yCOM*np.sin(phi)*omega          # vertical velocity of the COM

    if not trick['airborne'] and yC > yTakeoff and vyC > 0:
        tAir = 2*vyC/g                            # time until the COM is back at yTakeoff
        side = 1 if q[0] > 0 else -1              # right wall: board at +90 deg, left wall: -90 deg
        phiWall = 2*np.pi*np.round((phi - side*np.pi/2)/(2*np.pi)) + side*np.pi/2   # land exactly parallel to the wall
        trick.update(airborne=True, t0=t, phi0=phi, phiEnd=phiWall + side*2*np.pi, Tspin=0.8*tAir)
        print('t = {:.2f} s: takeoff, {:.2f} s air time -> 360 backflip!'.format(t, tAir))
    if trick['airborne'] and yC < yTakeoff and vyC < 0:
        trick['airborne'] = False
        print('t = {:.2f} s: landed, rotated {:.0f} deg'.format(t, (phi - trick['phi0'])*180/np.pi))

    if not trick['airborne']:
        # balancing on the ramp: keep the board parallel to the surface below it (like a skater leaning with the ramp)
        phiT, omegaT = SurfaceAngle(q[0], q[1], qt[0], qt[1])
        phiT += 2*np.pi*np.round((phi - phiT)/(2*np.pi))   # same number of full turns as the board
        tau = kBalance*(phiT - phi) + dBalance*(omegaT - omega)
    else:
        # smooth target angle phi0 + 2 pi s(tau), s from 0 to 1 (cycloidal profile)
        Ts = trick['Tspin']
        s = min((t - trick['t0'])/Ts, 1)
        turn = trick['phiEnd'] - trick['phi0']
        phiT = trick['phi0'] + turn*(s - np.sin(2*np.pi*s)/(2*np.pi))
        omegaT = turn*(1 - np.cos(2*np.pi*s))/Ts if s < 1 else 0
        alphaT = turn*2*np.pi*np.sin(2*np.pi*s)/Ts**2 if s < 1 else 0
        tau = J_COM*alphaT + kSpin*(phiT - phi) + dSpin*(omegaT - omega)
    mbs.SetLoadParameter(lTorque, 'loadVector', [0, 0, tau])
    return True

mbs.SetPreStepUserFunction(PreStepTrick)

#++++++++++++++++++++++++++++++++++++++++++++++++++
# sensors: position and angle of the board
sCoords = mbs.AddSensor(SensorNode(nodeNumber=nSkater, storeInternal=True,
                                   outputVariableType=exu.OutputVariableType.Coordinates))

mbs.Assemble()

#++++++++++++++++++++++++++++++++++++++++++++++++++
# visualization
SC.visualizationSettings.general.autoFitScene = False
SC.visualizationSettings.openGL.advanced.initialCenterPoint = [0, 3.5, 0]
SC.visualizationSettings.openGL.advanced.initialZoom = 9
SC.visualizationSettings.openGL.multiSampling = 4
SC.visualizationSettings.openGL.lineWidth = 3
SC.visualizationSettings.nodes.show = False
SC.visualizationSettings.markers.show = False
SC.visualizationSettings.loads.show = False
SC.visualizationSettings.view0.scene.drawCoordinateSystem = False
SC.visualizationSettings.general.showSolverInformation = False

#++++++++++++++++++++++++++++++++++++++++++++++++++
# simulation settings
simulationSettings = exu.SimulationSettings()
simulationSettings.timeIntegration.numberOfSteps = int(T/h)
simulationSettings.timeIntegration.endTime = T
simulationSettings.timeIntegration.realtime.active = simulateInRealtime and useRenderer
simulationSettings.timeIntegration.newton.useModifiedNewton = True
simulationSettings.solution.file.writePeriod = 0.02
simulationSettings.solution.sensors.writePeriod = 0.005
simulationSettings.timeIntegration.verboseMode = 0

if useRenderer:
    SC.renderer.Start()
    SC.renderer.DoIdleTasks()
mbs.SolveDynamic(simulationSettings=simulationSettings, solverType=exu.DynamicSolverType.GeneralizedAlpha)
if useRenderer:
    SC.renderer.DoIdleTasks()
    SC.renderer.Stop()

#++++++++++++++++++++++++++++++++++++++++++++++++++
# plot board angle and height
if showPlots:
    data = mbs.GetSensorStoredData(sCoords)   # columns: time, dx, dy, dphi (displacements; reference y added below)
    t = data[:, 0]
    fig, ax = plt.subplots(2, 1, sharex=True)
    ax[0].plot(t, data[:, 3]*180/np.pi)
    ax[0].set_ylabel('board angle [deg]')
    ax[1].plot(t, data[:, 2] + rWheel + hTruck + 1e-3, label='board')
    ax[1].axhline(H, color='k', ls='--', label='coping')
    ax[1].set_ylabel('height [m]')
    ax[1].set_xlabel('time [s]')
    ax[1].legend()
    for a in ax: a.grid(True)
    plt.show()
