"""Small procedural art toolkit with smooth normals and hard-edged boxes."""
import math
from panda3d.core import Geom,GeomNode,GeomVertexData,GeomVertexFormat,GeomVertexWriter,GeomTriangles,Vec3,Point3,NodePath,Quat,Material
def mesh(parent,name,vertices,faces,color,normals=None):
    if normals is None:
        normals=[Vec3(0,0,0) for _ in vertices]
        for a,b,c in faces:
            n=(Vec3(*vertices[b])-Vec3(*vertices[a])).cross(Vec3(*vertices[c])-Vec3(*vertices[a]))
            for i in (a,b,c):normals[i]+=n
        for n in normals:
            if n.lengthSquared()>1e-12:n.normalize()
    data=GeomVertexData(name,GeomVertexFormat.getV3n3(),Geom.UHStatic)
    v=GeomVertexWriter(data,'vertex');n=GeomVertexWriter(data,'normal')
    for p,q in zip(vertices,normals):v.addData3f(*p);n.addData3f(*q)
    triangles=GeomTriangles(Geom.UHStatic)
    for face in faces:triangles.addVertices(*face)
    g=Geom(data);g.addPrimitive(triangles);gn=GeomNode(name);gn.addGeom(g)
    node=parent.attachNewNode(gn);node.setColor(*color);node.setTwoSided(True)
    return node
def gloss(node,shininess=40):
    m=Material();m.setSpecular((.30,.30,.30,1));m.setShininess(shininess);node.setMaterial(m);return node
def box(p,name,pos,scale,col):
    v=[];f=[]
    c=[(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]
    for ids in ((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)):
        j=len(v);v.extend(c[i] for i in ids);f.extend(((j,j+1,j+2),(j,j+2,j+3)))
    n=mesh(p,name,v,f,col);n.setPos(*pos);n.setScale(*scale);return n
def sphere(p,name,pos,scale,col,segments=24,rings=16):
    v=[];f=[]
    for j in range(rings+1):
        a=math.pi*j/rings
        for i in range(segments):
            b=2*math.pi*i/segments
            v.append((math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a)))
    for j in range(rings):
        for i in range(segments):
            a=j*segments+i;b=j*segments+(i+1)%segments
            f.extend(((a,a+segments,b+segments),(a,b+segments,b)))
    n=mesh(p,name,v,f,col,v);n.setPos(*pos);n.setScale(*scale);return n
def lathe(p,name,pos,profile,col,segments=64,power=1):
    v=[];f=[]
    def q(x):return math.copysign(abs(x)**power,x)
    for rx,ry,z in profile:
        for i in range(segments):
            t=2*math.pi*i/segments;v.append((rx*q(math.cos(t)),ry*q(math.sin(t)),z))
    for j in range(len(profile)-1):
        for i in range(segments):
            a=j*segments+i;b=j*segments+(i+1)%segments
            f.extend(((a,b,b+segments),(a,b+segments,a+segments)))
    n=mesh(p,name,v,f,col);n.setPos(*pos);return n
def rounded(p,name,pos,scale,col):
    x,y,z=scale
    profile=[(0,0,-z),(.85*x,.85*y,-z),(x,y,-.76*z),(x,y,.76*z),(.85*x,.85*y,z),(0,0,z)]
    return lathe(p,name,pos,profile,col,48,.30)
def tube(p,name,a,b,r,col,segments=20):
    n=lathe(p,name,(0,0,0),[(0,0,0),(1,1,0),(1,1,1),(0,0,1)],col,segments)
    set_tube(n,a,b,r);return n
def set_tube(n,a,b,r):
    a=Point3(*a);b=Point3(*b);d=b-a;l=d.length();n.setPos(a);n.setScale(r,r,max(.001,l))
    if l<1e-8:return
    d.normalize();z=Vec3(0,0,1);axis=z.cross(d);dot=max(-1,min(1,z.dot(d)));q=Quat()
    if axis.lengthSquared()<1e-9:q.setFromAxisAngle(180 if dot<0 else 0,Vec3(1,0,0))
    else:axis.normalize();q.setFromAxisAngle(math.degrees(math.acos(dot)),axis)
    n.setQuat(q)
def ring(p,name,pos,rx,ry,width,col):
    return lathe(p,name,pos,[(rx-width,ry-width,0),(rx,ry,0)],col)
