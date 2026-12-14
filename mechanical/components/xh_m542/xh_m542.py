"""Parametric mechanical reconstruction of XH-M542 V3, in millimetres.
Origin: lower-left PCB corner, connector edge at Y=0, PCB underside Z=0.
External dimensions use vendor nominal values; component envelopes use photo
ratios and reference datasheets. Exact suppliers and mounting pattern are unverified.
Run: python xh_m542.py [--render]  (CadQuery 2.8, VTK optional).
"""
from pathlib import Path
import argparse, json, math
import cadquery as cq

OUT = Path(__file__).resolve().parent
P = dict(board_length=79.0, board_width=54.0, board_thickness=1.6,
         mounting_inset_x=3.8, mounting_inset_y=4.0, mounting_diameter=3.3,
         mounting_pad_diameter=5.8, sink_width=51.8, sink_depth=26.2,
         sink_base=1.7, sink_pin_height=10.4, sink_cols=10, sink_rows=8,
         terminal_pitch=5.08, terminal_width=10.8, terminal_depth=10.2,
         terminal_height=10.2, cap_diameter=10.0, cap_height=9.35,
         cap_base_height=.85, cap_base_width=10.3, inductor_width=12.5,
         inductor_height=7.0, trimmer_width=6.5, trimmer_depth=6.5,
         trimmer_height=4.2, terminal_pin_y=7.6, terminal_screw_y=7.4,
         terminal_centers=(18.8,39.7,60.3))
Z = P['board_thickness']
COLORS = dict(pcb=(.025,.30,.45), aluminum=(.74,.76,.77), black=(.105,.11,.12),
              dark=(.13,.14,.16), ferrite=(.29,.29,.31), green=(.19,.55,.35),
              silver=(.74,.76,.77), brass=(.63,.48,.21), yellow=(.93,.84,.27),
              white=(.90,.92,.89), blue=(.10,.29,.64), solder=(.63,.65,.66),
              masktrace=(.035,.36,.48), ceramic=(.63,.42,.23))
parts=[]
assembly=cq.Assembly(name='XH-M542_V3')
def add(name, obj, color):
    if isinstance(obj, cq.Workplane): obj=obj.val() if len(obj.vals())==1 else cq.Compound.makeCompound(obj.vals())
    if not obj.isValid(): raise ValueError(f'Invalid part {name}')
    rgb=COLORS[color] if isinstance(color,str) else color
    assembly.add(obj,name=name,color=cq.Color(*rgb)); parts.append((name,obj,rgb)); return obj

def box(w,d,h,x,y,z):
    return cq.Workplane('XY').box(w,d,h,centered=(True,True,False)).translate((x,y,z)).val()
def cylinder(d,h,x,y,z):
    return cq.Workplane('XY').circle(d/2).extrude(h).translate((x,y,z)).val()
def rounded(w,d,h,r,x,y,z):
    return cq.Workplane('XY').box(w,d,h,centered=(True,True,False)).edges('|Z').fillet(r).translate((x,y,z)).val()
def ring(od,id,h,x,y,z):
    return cq.Workplane('XY').circle(od/2).circle(id/2).extrude(h).translate((x,y,z)).val()
def compound(shapes): return cq.Compound.makeCompound(shapes)
def silk(label,x,y,size=1.8,z=Z+.025,angle=0):
    obj=cq.Workplane('XY').text(label,size,.018,combine=False,font='DejaVu Sans',kind='regular').val()
    return obj.rotate((0,0,0),(0,0,1),angle).translate((x,y,z))

def build():
    L,W=P['board_length'],P['board_width']; ix,iy=P['mounting_inset_x'],P['mounting_inset_y']; hd=P['mounting_diameter']
    holes=[(x,y) for x in (ix,L-ix) for y in (iy,W-iy)]
    pcb=box(L,W,Z,L/2,W/2,0)
    for x,y in holes: pcb=pcb.cut(cylinder(hd+.10,Z+2,x,y,-1))
    # Through-hole bores for the six terminal pins and four film-capacitor leads.
    for cx in P['terminal_centers']:
        for side in (-1,1): pcb=pcb.cut(cylinder(1.35,Z+2,cx+side*P['terminal_pitch']/2,P['terminal_pin_y'],-1))
    for cx in (34.8,44.1):
        for side in (-1,1): pcb=pcb.cut(cylinder(.85,Z+2,cx+side*2.5,48.2,-1))
    add('PCB_FR4_blue',pcb,'pcb')
    for i,(x,y) in enumerate(holes,1):
        add(f'Mount_{i}_top_annulus',ring(P['mounting_pad_diameter'],hd,.035,x,y,Z),'silver')
        add(f'Mount_{i}_bottom_annulus',ring(P['mounting_pad_diameter'],hd,.035,x,y,-.035),'silver')
        add(f'Mount_{i}_hole_wall',ring(hd+.10,hd,Z,x,y,0),'silver')
    # Heatsink: photo-derived cross-cut rectangular pin array, 10 x 8.
    sx,sy=38.9,27.1; sw,sd=P['sink_width'],P['sink_depth']; sb=P['sink_base']; zbase=Z+1.5
    # The hidden chip and thermal interface are only envelope proxies.
    add('U1_TPA3116D2_package_proxy',box(11.0,6.1,1.1,sx,sy,Z),'dark')
    add('U1_thermal_interface_proxy',box(10.8,6.0,.4,sx,sy,Z+1.1),'silver')
    base=box(sw,sd,sb,sx,sy,zbase)
    nc,nr=P['sink_cols'],P['sink_rows']; px=sw/nc; py=sd/nr
    pins=[]
    for i in range(nc):
        for j in range(nr):
            x=sx-sw/2+px*(i+.5);y=sy-sd/2+py*(j+.5)
            pins.append(box(px-.95,py-1.10,P['sink_pin_height'],x,y,zbase+sb))
    heat=base.fuse(*pins).clean()
    add('Heatsink_black_crosscut_10x8',heat,'black')
    # Six 330 uF / 35 V cans, silver top and black moulded base.
    for i,(x,y) in enumerate([(6.9,y) for y in (16.1,27.6,39.0)]+[(72.4,y) for y in (16.1,27.6,39.0)],1):
        add(f'C_bulk_{i}_base',rounded(P['cap_base_width'],P['cap_base_width'],P['cap_base_height'],.85,x,y,Z),'black')
        add(f'C_bulk_{i}_can',cylinder(P['cap_diameter'],P['cap_height'],x,y,Z+P['cap_base_height']),'aluminum')
        # Polarity stripe on top: clipped disk sector represented as thin decal.
        side=-1 if x<40 else 1
        stripe=cylinder(P['cap_diameter']-.25,.018,x,y,Z+P['cap_base_height']+P['cap_height']).intersect(box(2.4,11,.05,x+side*4.05,y,Z+P['cap_base_height']-.01+P['cap_height']))
        add(f'C_bulk_{i}_polarity',stripe,'dark')
        for n,(s,dy) in enumerate([('330',1.9),('35V',0),('UT',-1.9)]):
            add(f'C_bulk_{i}_print_{n}',silk(s,x-side*.55,y+dy,1.65,Z+P['cap_base_height']+P['cap_height']+.022,0 if x<40 else 180),'dark')
        for side2 in (-1,1):
            add(f'C_bulk_{i}_pad_{side2}',box(1.7,4.0,.09,x+side2*5.15,y,Z),'solder')
    # Two shielded 330-marked inductors, with circular ferrite cores.
    for i,x in enumerate((21.8,57.0),1):
        y=46.5
        add(f'L{i}_shield',rounded(P['inductor_width'],P['inductor_width'],P['inductor_height']-.3,.9,x,y,Z),'ferrite')
        add(f'L{i}_core_ring',ring(11.0,9.8,.22,x,y,Z+P['inductor_height']-.3),'black')
        add(f'L{i}_core',cylinder(9.8,.30,x,y,Z+P['inductor_height']-.3),'ferrite')
        add(f'L{i}_330_marking',silk('330',x,y,2.7,Z+P['inductor_height']+.02,180),'dark')
        for s in (-1,1):add(f'L{i}_contact_{s}',box(1.5,6.0,.3,x+s*6.2,y,Z),'silver')
    # Two box film capacitors (684J 63 marking), photo-derived dimensions.
    for i,x in enumerate((34.8,44.1),1):
        y=48.2; h=8.0
        add(f'C_film_{i}_body',rounded(7.5,5.5,h,.32,x,y,Z+.25),'yellow')
        add(f'C_film_{i}_marking',silk('684J 63',x,y,1.25,Z+.25+h+.015,0 if i==1 else 180),'dark')
        for s in (-1,1):add(f'C_film_{i}_lead_{s}',cylinder(.65,Z+1.05,x+s*2.5,y,-.8),'silver')
        add(f'C_filter_{i}_SMD',box(2.0,1.25,.65,x,43.2,Z),'ceramic')
        for s in (-1,1):add(f'C_filter_{i}_termination_{s}',box(.38,1.25,.70,x+s*.84,43.2,Z),'silver')
    # Screw terminals: actual front wire-entry cavities and slotted screws.
    term_y=P['terminal_pin_y']; tw,td,th,pitch=(P[k] for k in ('terminal_width','terminal_depth','terminal_height','terminal_pitch'))
    for label,x in [('IN',18.8),('VCC',39.7),('OUT',60.3)]:
        body=rounded(tw,td,th,.25,x,term_y,Z)
        # Bevelled front lip and side interlock reliefs.
        yfront=term_y-td/2
        wedge=(cq.Workplane('YZ').polyline([(yfront-.2,Z+th-2.0),
              (yfront-.2,Z+th+.1),(yfront+1.25,Z+th+.1)]).close()
              .extrude(tw+2).translate((x-tw/2-1,0,0)).val())
        body=body.cut(wedge)
        for side in (-1,1):
            body=body.cut(box(.42,1.8,th-.8,x+side*tw/2,term_y+2.7,Z+.4))
        for s in (-1,1):
            px2=x+s*pitch/2
            # opening faces the connector edge; screw access is vertical
            body=body.cut(box(3.55,5.6,3.8,px2,term_y-td/2+2.25,Z+1.5))
            body=body.cut(cylinder(3.9,2.0,px2,P['terminal_screw_y'],Z+th-1.8))
            body=body.cut(box(2.05,1.75,1.6,px2,term_y+3.45,Z+th-1.4))
            add(f'J_{label}_{s}_cage',box(2.9,3.65,2.8,px2,term_y-1.25,Z+1.75).cut(box(2.05,4.0,1.8,px2,term_y-1.25,Z+2.2)),'brass')
            sy2=P['terminal_screw_y']; screw=cylinder(3.55,.95,px2,sy2,Z+th-1.15)
            slot=box(3.7,.65,.42,px2,sy2,Z+th-.52).rotate((px2,sy2,0),(px2,sy2,1),35 if s==1 else 65)
            add(f'J_{label}_{s}_screw',screw.cut(slot),'silver')
            add(f'J_{label}_{s}_pin',box(.9,.9,Z+1.5,px2,term_y,-.8),'brass')
            add(f'J_{label}_{s}_bottom_solder',ring(2.2,.9,.20,px2,term_y,-.20),'solder')
        add(f'J_{label}_green_housing',body,'green')
    # Blue trim potentiometer, white slotted adjustment disk.
    x,y=29.5,5.5
    add('VR1_blue_body',rounded(P['trimmer_width'],P['trimmer_depth'],P['trimmer_height']-1.05,.5,x,y,Z),'blue')
    disk=cylinder(6.1,1.05,x,y,Z+P['trimmer_height']-1.05).cut(box(.95,5.6,.55,x,y,Z+P['trimmer_height']-.5))
    add('VR1_adjustment_disk',disk,'white')
    add('VR1_slot_insert',box(.55,4.9,.25,x,y,Z+P['trimmer_height']-.5),'brass')
    # Small electrolytics along the near heatsink edge.
    for i,(x,y,d,h) in enumerate([(27.6,11.3,4.1,5.2),(32.0,11.2,4.0,5.0),(48.0,11.1,4.3,5.3),(52.2,13.4,3.7,5.6)],1):
        add(f'C_small_{i}_sleeve',cylinder(d,h-.45,x,y,Z),'dark')
        add(f'C_small_{i}_top',cylinder(d-.35,.45,x,y,Z+h-.45),'silver')
        for s in (-1,1): add(f'C_small_{i}_solder_{s}',cylinder(.8,.35,x+s*d*.30,y,-.35),'solder')
    # Visible two rectangular power diodes near the VCC and OUT connectors.
    for i,y in enumerate((4.7,8.2),1):
        x=49.3
        add(f'D{i}_body',rounded(5.1,2.6,1.9,.18,x,y,Z),'dark')
        for s in (-1,1):add(f'D{i}_end_{s}',box(.85,2.2,.4,x+s*2.75,y,Z),'silver')
        add(f'D{i}_polarity',box(.35,2.5,.025,x+1.6,y,Z+1.9),'silver')
    # Major visible connector labels and PCB revision; no invented netlist.
    for i,(s,x) in enumerate([('- IN +',18.8),('- VCC +',39.7),('+ OUT -',60.3),('V3',75.2)]):
        add(f'Silkscreen_{i}',silk(s,x,1.25 if i<3 else 8.6,1.75 if i<3 else 1.65),'white')
    add('Bottom_board_identifier',silk('XH-M542',L/2,47.5,1.6,-.022,180),'white')
    # Bottom-side exposed pads and plated via field represented schematically.
    for i in range(6):
        for j in range(3):
            add(f'Via_field_{i}_{j}',ring(.55,.23,.025,36.4+i*.92,27.0+j*.90,-.025),'solder')
    return holes

def render(path):
    import vtk
    renderer=vtk.vtkRenderer(); renderer.SetBackground(0.94,0.96,0.98)
    window=vtk.vtkRenderWindow(); window.SetOffScreenRendering(1);window.AddRenderer(renderer);window.SetSize(1500,1050);window.SetMultiSamples(8)
    for name,obj,rgb in parts:
        verts,tri=obj.tessellate(.12,.15)
        pts=vtk.vtkPoints(); [pts.InsertNextPoint(v.x,v.y,v.z) for v in verts]
        cells=vtk.vtkCellArray()
        for a,b,c in tri:
            cells.InsertNextCell(3);cells.InsertCellPoint(a);cells.InsertCellPoint(b);cells.InsertCellPoint(c)
        mesh=vtk.vtkPolyData();mesh.SetPoints(pts);mesh.SetPolys(cells)
        normals=vtk.vtkPolyDataNormals();normals.SetInputData(mesh);normals.ComputePointNormalsOn();normals.SplittingOn();normals.SetFeatureAngle(35)
        mapper=vtk.vtkPolyDataMapper();mapper.SetInputConnection(normals.GetOutputPort());actor=vtk.vtkActor();actor.SetMapper(mapper)
        prop=actor.GetProperty();prop.SetColor(*rgb);prop.SetAmbient(.45);prop.SetDiffuse(.65);prop.SetSpecular(.17);prop.SetSpecularPower(25)
        renderer.AddActor(actor)
    cam=renderer.GetActiveCamera();cam.SetPosition(124,-113,158);cam.SetFocalPoint(39.5,27,6);cam.SetViewUp(0,0,1);cam.ParallelProjectionOn();cam.SetParallelScale(44)
    renderer.ResetCameraClippingRange();window.Render()
    capture=vtk.vtkWindowToImageFilter();capture.SetInput(window);capture.ReadFrontBufferOff();capture.Update()
    writer=vtk.vtkPNGWriter();writer.SetFileName(str(path));writer.SetInputConnection(capture.GetOutputPort());writer.Write();window.Finalize()

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--render',action='store_true');args=parser.parse_args()
    holes=build()
    step=OUT/'XH-M542_V3_refined.stp';assembly.export(str(step),exportType='STEP',mode='default')
    obj=compound([o for _,o,_ in parts]);cq.exporters.export(obj,str(OUT/'XH-M542_V3_refined.stl'),tolerance=.08,angularTolerance=.15)
    bb=obj.BoundingBox(); imported=cq.importers.importStep(str(step)); solids=imported.solids().vals(); ib=imported.val().BoundingBox()
    report={'units':'mm','cadquery_version':cq.__version__,'nominal_pcb':[P['board_length'],P['board_width'],Z],
            'mounting_centers':holes,'mounting_pitch':[P['board_length']-2*P['mounting_inset_x'],P['board_width']-2*P['mounting_inset_y']],
            'mounting_hole_diameter':P['mounting_diameter'],'assembly_bbox':[round(bb.xlen,3),round(bb.ylen,3),round(bb.zlen,3)],
            'z_range':[round(bb.zmin,3),round(bb.zmax,3)],'part_count':len(parts),'step_solid_count':len(solids),
            'step_all_solids_valid':all(s.isValid() for s in solids),'step_bbox':[round(ib.xlen,3),round(ib.ylen,3),round(ib.zlen,3)],
            'parameters':P,'limitations':['Nominal board dimensions from vendor listings; visible packages cross-checked against comparable component datasheets; exact manufacturers, individual positions and hole sizes remain unverified.','Hidden IC and thermal interface are simplified proxies; no electrical routing or netlist.','STL is an assembly reference, not a printable enclosure or a single watertight solid.']}
    (OUT/'validation.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
    if args.render:render(OUT/'XH-M542_V3_refined_isometric.png')
if __name__=='__main__':main()
