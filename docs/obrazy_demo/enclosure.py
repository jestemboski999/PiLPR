"""Render PiLPR hardware from the published 3MF files using VTK and vhs.py."""
from functools import lru_cache
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
import zipfile

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import vtk
from vtk.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray
import vhs

DIR = Path(vhs.REPO) / "hardware" / "V5"
if len(sys.argv) > 1:
    vhs.VT323 = sys.argv[1]
ren = vtk.vtkRenderer()
win = vtk.vtkRenderWindow()
win.SetOffScreenRendering(1)
win.SetAlphaBitPlanes(1)
win.SetMultiSamples(0)
win.AddRenderer(ren)
ren.SetBackgroundAlpha(0)
for pos, power, color in [((-.4,.75,1),.98,(1,.91,1)), ((1,.24,.1),.54,(.61,.71,1)), ((-.7,.45,-1),.86,(.96,.5,.88))]:
    light = vtk.vtkLight()
    light.SetLightTypeToCameraLight()
    light.SetPosition(*pos)
    light.SetColor(*color)
    light.SetIntensity(power)
    ren.AddLight(light)


@lru_cache(None)
def mesh(n):
    with zipfile.ZipFile(next(DIR.glob(f"0{n}_*.3mf"))) as z:
        root = ET.fromstring(z.read("3D/3dmodel.model"))
    xyz = np.array([[float(e.get(i)) for i in "xyz"] for e in root.findall(".//{*}vertex")])
    ids = np.array([[int(e.get(i)) for i in ("v1","v2","v3")] for e in root.findall(".//{*}triangle")],dtype=np.int64)
    if n == 1:
        xyz *= [1,-1,-1]
    xyz += [2.2,2.5,{1:1.6,2:-48,3:-56}[n]]
    pts = vtk.vtkPoints()
    pts.SetData(numpy_to_vtk(xyz,deep=True))
    cells = vtk.vtkCellArray()
    cells.SetData(3,numpy_to_vtkIdTypeArray(ids.ravel(),deep=True))
    obj = vtk.vtkPolyData()
    obj.SetPoints(pts)
    obj.SetPolys(cells)
    return obj


def show(data, color, dz=0):
    m = vtk.vtkPolyDataMapper()
    m.SetInputData(data)
    m.ScalarVisibilityOff()
    actor = vtk.vtkActor()
    actor.SetMapper(m)
    actor.SetPosition(0,0,-dz)
    p = actor.GetProperty()
    p.SetColor(*[i/255 for i in color])
    p.SetAmbient(.32)
    p.SetDiffuse(.74)
    p.SetSpecular(.15)
    p.SetSpecularPower(24)
    ren.AddActor(actor)
    return actor


def box(bounds, color, dz=0):
    shape = vtk.vtkCubeSource()
    shape.SetBounds(*bounds)
    shape.Update()
    return show(shape.GetOutput(),color,dz)


def display():
    plane = vtk.vtkPlaneSource()
    plane.SetOrigin(-44.6,-26.3,0)
    plane.SetPoint1(44.5,-26.3,0)
    plane.SetPoint2(-44.6,26.3,0)
    plane.Update()
    screen = show(plane.GetOutput(),(255,255,255))
    image = vtk.vtkPNGReader()
    image.SetFileName(vhs.REPO + "/docs/images/ekran_jazda.png")
    tex = vtk.vtkTexture()
    tex.SetInputConnection(image.GetOutputPort())
    tex.InterpolateOn()
    screen.SetTexture(tex)
    screen.GetProperty().LightingOff()


def radar(dz):
    # Simplified antenna artwork, not a PCB layout.
    box((-26.5,26.5,-31,38,-53.6,-52.55),(32,30,42),dz)
    for x in (-19,-14,-9,-4,4,9,14,19):
        box((x-.19,x+.19,-24,31,-53.68,-53.61),vhs.ZLOTY,dz)
        for y in range(-23,32,5):
            box((x-1.42,x+1.42,y-1,y+1,-53.72,-53.65),vhs.ZLOTY,dz)


# Transparent CAD render for builds without the separate board meshes.
STACK = Path(__file__).with_name("electronics.png")


def boards(folder):
    """The PLYs share the same millimetre coordinates as the assembled case."""
    from vtk.util.numpy_support import vtk_to_numpy
    for name, distance in [("Ekran", 125), ("Pi5", 197), ("HAT", 254)]:
        reader = vtk.vtkPLYReader()
        reader.SetFileName(str(folder / (name + ".ply")))
        reader.Update()
        data = reader.GetOutput()
        if not data.GetNumberOfCells():
            raise ValueError(f"Missing board geometry for {name}")
        centers = vtk.vtkCellCenters()
        centers.SetInputData(data)
        centers.Update()
        x, y, z = vtk_to_numpy(centers.GetOutput().GetPoints().GetData()).T
        colors = np.full((len(z), 3), (62, 70, 91), dtype=np.uint8)
        if name == "Pi5":
            colors[(z > -12.4) & (z < -10.4)] = (71, 183, 130)
            colors[(x < -25) & (z <= -12.4)] = (180, 187, 211)
            colors[(y > 22) & (z < -14)] = vhs.ZLOTY
        elif name == "HAT":
            colors[(z < -29.8) & (z > -31.7)] = (53, 162, 137)
            colors[z < -33] = (131, 147, 177)
            colors[z > -29.8] = (225, 175, 85)
        else:
            colors[z < -3] = (95, 119, 170)
            colors[z < -7] = vhs.ZLOTY
        data.GetCellData().SetScalars(numpy_to_vtk(colors, deep=True))
        actor = show(data, (255, 255, 255), distance)
        actor.GetMapper().SetScalarModeToUseCellData()
        actor.GetMapper().ScalarVisibilityOn()


def render(view):
    body = (144,133,164)
    lid = (151,144,177)
    if view in ("intake", "exhaust"):
        show(mesh(1),body)
        eye = (-1,-.60,-.33) if view == "intake" else (1,-.46,.44)
        ctr,span = (2,2.5,-23),130
    elif view == "tabs":
        show(mesh(3),lid)
        ctr,eye,span = (2,2.5,-50),(.35,-.65,1),108
    elif view in ("exploded", "boards"):
        if view == "boards":
            boards(Path(sys.argv[2]))
        else:
            show(mesh(1),body)
            show(mesh(2),vhs.CYJAN,329)
            radar(401)
            for x in (-24.25, 24.25):
                for y in (-28.75, 35.75):
                    ring = vtk.vtkDiskSource()
                    ring.SetInnerRadius(1.25)
                    ring.SetOuterRadius(2.6)
                    ring.SetCircumferentialResolution(36)
                    spacer = vtk.vtkLinearExtrusionFilter()
                    spacer.SetInputConnection(ring.GetOutputPort())
                    spacer.SetExtrusionTypeToVectorExtrusion()
                    spacer.SetVector(0, 0, 4.54)
                    spacer.Update()
                    show(spacer.GetOutput(), vhs.ZLOTY).SetPosition(x, y, -424)
            show(mesh(3),lid,470)
        ctr,eye,span = (0,2.5,-267),(-1,.32,-.64),195
    else:
        show(mesh(1),body)
        show(mesh(3),lid)
        display()
        box((-40,44,-26,26,-42,-1),(27,21,35))
        radar(0)
        box((-44,-41,-9,30,-32,-9),(38,32,49))
        for y in (-7.6,10.8):
            box((-45,-41,y,y+15,-29,-11),(155,155,177))
            for z in (-27,-19):
                box((-45.1,-45,y+1,y+14,z,z+6),(30,24,40))
                box((-45.2,-45,y+2,y+13,z+2,z+4),vhs.CYJAN)
        ctr,eye,span = (2,2.5,-26),(-.58,.36,1),129
        if view == "rear":
            box((-70,-41,-23.5,-7.5,-43.35,-43.05),(229,137,62))
            for i in range(16):
                y = -23.2+i
                box((-70,-48,y,y+.24,-43.39,-43.35),vhs.ZLOTY)
            ctr,eye,span = (0,2.5,-26),(-.93,.44,-1),137
    h = 1460
    w = 4140 if view in ("exploded", "boards") else 2100
    win.SetSize(w,h)
    cam = ren.GetActiveCamera()
    cam.SetFocalPoint(*ctr)
    cam.SetPosition(*(np.array(ctr)+500*np.array(eye)))
    cam.SetViewUp(0,1,0)
    cam.ParallelProjectionOn()
    cam.SetParallelScale(span/2)
    ren.ResetCameraClippingRange()
    win.Render()
    shot = vtk.vtkWindowToImageFilter()
    shot.SetInput(win)
    shot.SetInputBufferTypeToRGBA()
    shot.Update()
    from vtk.util.numpy_support import vtk_to_numpy
    a = vtk_to_numpy(shot.GetOutput().GetPointData().GetScalars()).reshape(h,w,4)
    img = Image.fromarray(a[::-1].copy())
    ren.RemoveAllViewProps()
    if view == "boards":
        img.save(STACK, optimize=True)
        return img
    if view == "exploded":
        with Image.open(STACK) as layer:
            return Image.alpha_composite(img, layer)
    return img.crop(img.getbbox())


def place(img, center, size):
    img = img.copy()
    img.thumbnail(size,Image.Resampling.LANCZOS)
    x,y = center[0]-img.width//2,center[1]-img.height//2
    mask = Image.new("L",page.size)
    mask.paste(img.getchannel("A"),(x,y+20))
    page.paste((0,0,0),(0,0),mask.filter(ImageFilter.GaussianBlur(24)))
    page.paste(img,(x,y),img)


def text(x,y,label,size,color=vhs.TEKST,anchor="lm"):
    d.text((x,y),label,font=vhs.font(size),fill=color,anchor=anchor)


def sheet(title, right, height):
    global page,d
    page = vhs.tlo(1920,height,seed=36,smugi=9,gwiazdki=0)
    d = ImageDraw.Draw(page)
    for x,y in [(86,215),(1820,height-175)]:
        vhs.gwiazdka(page,x,y,12)
    text(70,67,"PiLPR",68)
    text(246,69,"/  "+title,56,vhs.CYJAN)
    text(1848,68,right,49,vhs.ZLOTY,"rm")
    d.line((72,125,1848,125),vhs.RAMKA,2)
    for x,c in [(72,vhs.MAGENTA),(116,vhs.CYJAN)]:
        d.rectangle((x,122,x+35,128),c)


def save(name):
    vhs.linie(page,4,.14).save(DIR/(name+".png"),optimize=True)


if len(sys.argv) > 2:
    render("boards")
front,rear,exp,tabs = map(render,["front","rear","exploded","tabs"])
intake, exhaust = map(render, ["intake", "exhaust"])
win.Finalize()
for en in (False,True):
    suffix = "_en" if en else ""
    sheet("ENCLOSURE V5 AIR" if en else "OBUDOWA V5 AIR",
          "100 x 80 x 57.6 mm" if en else "100 x 80 x 57,6 mm",948)
    place(front,(500,482),(828,600))
    place(rear,(1420,482),(866,600))
    text(500,857,'WAVESHARE 3.5" DSI (H)',55,vhs.TEKST,"mm")
    text(1420,857,"RADAR  /  HLK-LD2415H",55,vhs.TEKST,"mm")
    save("V5_Widok"+suffix)
    sheet("ASSEMBLY" if en else "MONTAŻ","V5 AIR   /   3MF + STEP",1220)
    place(exp,(960,499),(1920,678))
    labels = [
        (211, "COVER" if en else "POKRYWA", vhs.TEKST),
        (413, "RADAR", vhs.ZLOTY),
        (643, "CARRIER" if en else "PŁYTA", vhs.CYJAN),
        (898, "AI HAT+ 2", vhs.ZLOTY),
        (1130, "RASPBERRY PI 5", vhs.ZIELONY),
        (1365, 'DSI 3.5"' if en else 'DSI 3,5"', vhs.CYJAN),
        (1670, "BODY" if en else "KORPUS", vhs.TEKST),
    ]
    for x,label,col in labels:
        text(x,860,label,42,col,"mm")
    text(887,211,"HAILO-10H",51,vhs.ZLOTY,"mm")
    d.line((887,251,887,306,839,354,839,420),vhs.ZLOTY,3)
    d.ellipse((832,413,846,427),vhs.ZLOTY)
    d.line((72,910,1848,910),vhs.RAMKA,2)
    place(tabs,(267,1064),(335,251))
    text(515,1014,"8 LOCATING TABS" if en else "8 JĘZYCZKÓW",51,vhs.CYJAN)
    text(515,1098,"4 x M3 x 12 mm",46)
    text(1030,1014,"RADAR",51,vhs.ZLOTY)
    text(1030,1098,"4 x M2 x 12 mm",46)
    text(1480,1014,"SPACERS" if en else "TULEJKI",51,vhs.ZIELONY)
    text(1480,1098,"4 x 4.54 mm" if en else "4 x 4,54 mm",46)
    save("V5_Montaz"+suffix)

    sheet("UPPER BAY" if en else "GÓRNA KIESZEŃ","10.9 mm" if en else "10,9 mm",980)
    text(676,198,"RADAR",48,vhs.ZLOTY,"mm")
    text(676,907,"DISPLAY" if en else "EKRAN",48,vhs.CYJAN,"mm")
    vhs.ramka(d,(76,255,1276,807),vhs.TEKST,4,22)
    d.line((72,431,72,640),vhs.CYJAN,9)
    for x,y,X,Y,label,c in [
        (113,549,585,783,"01",vhs.CYJAN),
        (811,549,1171,789,"02",vhs.ZIELONY),
        (796,317,1162,497,"04",vhs.ZLOTY),
    ]:
        d.rectangle((x,y,X,Y),fill=tuple(i//4 for i in c))
        vhs.ramka(d,(x,y,X,Y),c,5,9)
        text((x+X)//2,(y+Y)//2,label,76,c,"mm")
    for x,y,r,label,c in [(458,423,120,"03",(218,134,212)),(695,543,105,'1/4"',vhs.TEKST)]:
        d.ellipse((x-r,y-r,x+r,y+r),fill=vhs.TLO_JASNE,outline=c,width=5)
        text(x,y,label,67,c,"mm")
    text(183,362,"USB-A",49,vhs.CYJAN)
    names = (["CONVERTER","SPEAKER","RTC BATTERY","AMPLIFIER"] if en else
             ["PRZETWORNICA","GŁOŚNIK","BATERIA RTC","WZMACNIACZ"])
    for i,(name,col) in enumerate(zip(names,[vhs.CYJAN,vhs.ZIELONY,(218,134,212),vhs.ZLOTY])):
        text(1360,339+122*i,f"0{i+1}",51,col)
        text(1455,339+122*i,name,51)
    save("V5_Kieszen"+suffix)

    sheet("VENTILATION" if en else "WENTYLACJA", "V5 AIR   /   ACTIVE COOLER", 980)
    place(intake,(485,464),(800,578))
    place(exhaust,(1435,464),(800,578))
    text(485,818,"USB-A  +  USB-C",56,vhs.CYJAN,"mm")
    text(1435,818,"HEATSINK SIDE" if en else "STRONA RADIATORA",56,vhs.ZLOTY,"mm")
    text(485,898,"Keep the lower vents clear" if en else "Zostaw wolne dolne wloty",43,vhs.TEKST,"mm")
    text(1435,898,"13 extra slots" if en else "13 dodatkowych szczelin",43,vhs.TEKST,"mm")
    save("V5_Air"+suffix)
