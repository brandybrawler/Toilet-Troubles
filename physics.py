"""Fixed-step simulation; independent of Panda3D."""
from dataclasses import dataclass
from math import sin, cos, hypot, exp

STEP=1/120
RIM_Z=.94
BOWL_Y=1.12
RX=.43
RY=.54
ORIGIN=(0,-1.57,1.08)
GRAVITY=8.8
CAPACITY=240

@dataclass(frozen=True)
class Stage:
    name:str
    sway:float
    frequency:float
    spread:float
    lag:float
    pressure:float

STAGES=(
    Stage("01 / THE MORNING RUSH",.27,2.1,.040,.13,.12),
    Stage("02 / SHAKY HANDS",.40,2.8,.065,.19,.19),
    Stage("03 / TOTAL CHAOS",.57,3.6,.09,.24,.25),
)

def inside_bowl(x,y):
    return (x/RX)**2+((y-BOWL_Y)/RY)**2<=1

def smooth_aim(current,target,dt,lag):
    f=1-exp(-dt/lag)
    return tuple(a+(b-a)*f for a,b in zip(current,target))

def effective_aim(aim,t,stage,remaining,phase=0):
    a=stage.sway
    return (aim[0]+a*(.79*sin(t*stage.frequency+phase)+.31*sin(t*stage.frequency*2.23+.5)),
            aim[1]+a*(.72*cos(t*stage.frequency*.81+phase)+.25*sin(t*stage.frequency*1.7))
            -stage.pressure*(1-remaining)+stage.pressure*sin(t*3.4+phase))

def aim_velocity(x,y):
    ox,oy,oz=ORIGIN
    t=max(.46,min(.86,.36+hypot(x-ox,y-oy)*.105))
    return ((x-ox)/t,(y-oy)/t,(RIM_Z-oz+.5*GRAVITY*t*t)/t)

@dataclass
class Drop:
    x:float
    y:float
    z:float
    vx:float
    vy:float
    vz:float
    age:float=0
    def advance(self,dt):
        x,y,z=self.x,self.y,self.z
        self.x+=self.vx*dt; self.y+=self.vy*dt
        self.z+=self.vz*dt-.5*GRAVITY*dt*dt
        self.vz-=GRAVITY*dt; self.age+=dt
        if z>=RIM_Z>=self.z and self.vz<0:
            f=(z-RIM_Z)/max(1e-10,z-self.z)
            a=x+(self.x-x)*f;b=y+(self.y-y)*f
            if inside_bowl(a,b):return ('hit',a,b,RIM_Z)
            if (a/.64)**2+((b-BOWL_Y)/.75)**2<=1:return ('rim',a,b,RIM_Z)
        if self.z<=.042:return ('floor',self.x,self.y,.042)
        if self.age>3:return ('floor',self.x,self.y,.042)

@dataclass
class Score:
    capacity:int=CAPACITY
    emitted:int=0
    hits:int=0
    rim:int=0
    floor:int=0
    streak:int=0
    best_streak:int=0
    def emit(self):
        if self.emitted>=self.capacity:return False
        self.emitted+=1;return True
    def impact(self,kind):
        if kind=='hit':
            self.hits+=1;self.streak+=1;self.best_streak=max(self.best_streak,self.streak)
        elif kind=='rim':self.rim+=1;self.streak=0
        else:self.floor+=1;self.streak=0
    @property
    def misses(self):return self.rim+self.floor
    @property
    def resolved(self):return self.hits+self.misses
    @property
    def remaining(self):return self.capacity-self.emitted
    @property
    def accuracy(self):return 100*self.hits/max(1,self.resolved)
    @property
    def complete(self):return self.remaining==0 and self.resolved==self.emitted
    @property
    def grade(self):return next(g for n,g in ((98,'S'),(90,'A'),(75,'B'),(55,'C'),(0,'D')) if self.accuracy>=n)
    @property
    def points(self):return self.hits*10+self.best_streak*2
