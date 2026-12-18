#++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
#
# Details:  Starting script for all hands-on examples of the lecture
#           'Introduction to Scientific Computing: Practical Examples'.
#           It contains the imports, the system and the solver configuration;
#           build your model in the cell 'create the model'. The reference
#           solutions are Ex1PendulumReference.py (double pendulum) and
#           Ex2RollerCoasterReference.py (roller coaster, with antenna).
# Author:   Sebastian Weyrer
# Date:     2026-12-09
#
#++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

import exudyn as exu
from exudyn.utilities import * # includes itemInterface, rigidBodyUtilities and graphics
import exudyn.graphics as graphics
import numpy as np
import matplotlib.pyplot as plt
print('EXUDYN says hello with version', exu.config.Version() + '.')

#++++++++++++++++++++++++++++++++++++++++++++++++++
# define behavior of script
useRenderer = True          # [-] show the simulation in the renderer
simulateInRealtime = True   # [-] slow down the simulation to real time (only with renderer)
useSolutionViewer = False   # [-] write solution file and open the solution viewer after the simulation

#++++++++++++++++++++++++++++++++++++++++++++++++++
# define time parameters of simulation
T = 10                      # [s] time which is simulated
h = 1e-3                    # [s] step size of the simulation

#++++++++++++++++++++++++++++++++++++++++++++++++++
# initialize system container and multibody system
SC = exu.SystemContainer()
mbs = SC.AddSystem()




#++++++++++++++++++++++++++++++++++++++++++++++++++
# roller coaster track (examples 2 and 3): uncomment this block; it gives the marker mTrack on the track curve
# and the initial position and rotation of the car (positionStart, rotationStart) at the curve parameter sStart
import exudyn.curves as curves
from exudyn.cUtilities import Curve
##
## the track is built piece by piece; an arc bends towards the up direction of the car
track = curves.CurveBuilder(position=[0, 0, 13], tangent=[1, 0, -np.sqrt(3)], up=[0, 0, 1]) # start downwards at 60 deg
#
def SmoothArc(radius, angle, transitionLength=2, pitch=0):
##     # arc entered and left with linearly changing curvature (as a clothoid); a jump of the curvature would jerk the car
     track.Transition(transitionLength, radius=radius)                # turns by transitionLength/(2*radius)
     track.Helix(radius=radius, turns=(angle-transitionLength/radius)/(2*pi), pitch=pitch)
     track.Transition(transitionLength)                               # back to a straight line
#
radiusLoop = 30
track.Line(10)                                   # steep drop
SmoothArc(radius=4, angle=np.pi/3)               # bend into the horizontal
track.Line(3)
SmoothArc(radius=radiusLoop, angle=2*np.pi, pitch=1)      # vertical loop
track.Line(3)
SmoothArc(radius=4, angle=np.pi/3)               # bend upwards
track.Line(10)                                   # steep climb
trackSegments = track.Segments()
trackCurve = Curve(trackSegments)
#
def EvaluateTrack(s):
##     # position and rotation matrix [tangent, up, sideways] of the track at the curve parameter s (arc length)
     result = trackCurve.Evaluate(trackCurve.FindSegment(s), s)
     return np.array(result['position'][0]), np.array(result['frame'])
#
## # the track is drawn as one tube along the curve
trackSamplesList = [EvaluateTrack(s) for s in np.linspace(0, trackCurve.Length(), 200)] # positions and frames
oGround = mbs.CreateGround(graphicsDataList=[graphics.CheckerBoard(point=[12, 0, 0], size=40),
                                              graphics.Tube([p for (p, A) in trackSamplesList], [A[:, 0] for (p, A) in trackSamplesList],
                                                           radius=0.1, color=graphics.color.grey)])
mTrack = mbs.AddMarker(MarkerRigidCurve(markerNumber=mbs.AddMarker(MarkerBodyRigid(bodyNumber=oGround)),
                                         segments=trackSegments))
#
# # initial position and rotation of the car from the track, 1 m after its start
sStart = 1
positionStart, rotationStart = EvaluateTrack(sStart)

#%% create the model
# TODO: add ground, bodies, joints, loads and sensors here
mass = 1000
dimensionsCar = [2, 1, 1]   # [m] length (tangent), height (up), width (sideways): the local axes of the track frame
# reference point of the car = point on the track; the car sits on top of it, so the COM is half a height "up" (local y)
inertiaCar = InertiaCuboid(density=mass/np.prod(dimensionsCar), sideLengths=dimensionsCar).Translated([0, dimensionsCar[1]/2, 0])

objectCar = mbs.CreateRigidBody(inertia=inertiaCar, referencePosition=positionStart, referenceRotationMatrix=rotationStart,
                                gravity=[0, 0, -200],
                                graphicsDataList=[graphics.Brick(centerPoint=[0, dimensionsCar[1]/2, 0], size=dimensionsCar,
                                                                 color=graphics.color.red)])

marker = mbs.AddMarker(MarkerBodyRigid(bodyNumber=objectCar))   # car marker at the reference point (on the track)

# joint that keeps the car marker on the track curve (marker mTrack); the data node stores the active segment
# (-1: find it) and the curve parameter s, starting at sStart
nTrackData = mbs.AddNode(NodeGenericData(initialCoordinates=[-1, sStart], numberOfDataCoordinates=2))
mbs.AddObject(ObjectJointCurve(markerNumbers=[marker, mTrack], nodeNumber=nTrackData,
                               constrainRotations=[1, 1, 1]))   # car rotations locked to the track frame (tangent, normal, binormal)

# sensors: position and velocity of the car
nCar = mbs.GetObject(objectCar)['nodeNumber']
sPosCar = mbs.AddSensor(SensorNode(nodeNumber=nCar, storeInternal=True, outputVariableType=exu.OutputVariableType.Position))
sVelCar = mbs.AddSensor(SensorNode(nodeNumber=nCar, storeInternal=True, outputVariableType=exu.OutputVariableType.Velocity))


#++++++++++++++++++++++++++++++++++++++++++++++++++
# harmonic (physical) pendulum: rigid link (cuboid) hanging from a revolute joint at the origin,


#intertiaLink = InertiaCuboid(density=100, sideLengths=[0.1, 1, 0.1]).Translated([0, -0.5, 0]) # center of mass at the center of the cuboid
#
#oGround = mbs.CreateGround(graphicsDataList=[graphics.Basis()])
#phi0 =50*np.pi/180 # [rad] initial angle of the pendulum (small -> harmonic)
#oLink0 = mbs.CreateRigidBody(inertia=intertiaLink, referencePosition=[0, 0, 0], gravity=[0, -10, 0],
#                             initialRotationMatrix=RotationMatrixZ(phi0))
#
## second link (same as link 0), hanging from the lower end of link 0
## reference: straight below link 0 at [0, -1, 0]; initially moved to the rotated end of link 0 and rotated by phi0 as well
#pEnd0 = RotationMatrixZ(phi0) @ np.array([0, -1, 0])   # lower end of link 0 after the initial rotation
#oLink1 = mbs.CreateRigidBody(inertia=intertiaLink, referencePosition=[0, -1, 0], gravity=[0, -10, 0],
#                             initialDisplacement=list(pEnd0 - np.array([0, -1, 0])),
#                             initialRotationMatrix=RotationMatrixZ(phi0))
#
## revolute joints (axis z): ground - link 0 at the origin, link 0 - link 1 at the lower end of link 0
#mbs.CreateRevoluteJoint(itemNumbers=[oGround, oLink0], position=[0, 0, 0], axis=[0, 0, 1], useGlobalFrame=True)
#mbs.CreateRevoluteJoint(itemNumbers=[oLink0, oLink1], position=[0, -1, 0], axis=[0, 0, 1], useGlobalFrame=True)



mbs.Assemble()

#%% simulate dynamically (WYSWYS)
# general visualization settings
# visualizationSettings = SC.visualizationSettings
# visualizationSettings.nodes.show = True
# visualizationSettings.markers.show = True

# #++++++++++++++++++++++++++++++++++++++++++++++++++
# # simulation settings
simulationSettings = exu.SimulationSettings()
simulationSettings.timeIntegration.numberOfSteps = int(T/h)
simulationSettings.timeIntegration.endTime = T
simulationSettings.timeIntegration.realtime.active = simulateInRealtime
simulationSettings.solution.storeInternal = True
simulationSettings.timeIntegration.newton.useModifiedNewton = True

# #++++++++++++++++++++++++++++++++++++++++++++++++++
if useRenderer:
    SC.renderer.Start()
    SC.renderer.DoIdleTasks()
mbs.SolveDynamic(simulationSettings=simulationSettings,
                 solverType=exu.DynamicSolverType.GeneralizedAlpha)
if useRenderer:
    SC.renderer.DoIdleTasks()
    SC.renderer.Stop() # safely close rendering window!

# #++++++++++++++++++++++++++++++++++++++++++++++++++
if useSolutionViewer:
    mbs.SolutionViewer()

#++++++++++++++++++++++++++++++++++++++++++++++++++

