from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
qh = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
ql = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")

# High-Side MOSFET Connections
qh[1] += gate_h                      # Gate
qh[2] += vsw                        # Kelvin Source (Return for HS driver)
qh[3,4,5,6,7,8,9] += vsw            # Source pins
qh[10,11,12] += vbus_p              # Drain pins

# Low-Side MOSFET Connections
ql[1] += gate_l                      # Gate
ql[2] += gnd                        # Kelvin Source (Return for LS driver)
ql[3,4,5,6,7,8,9] += gnd             # Source pins
ql[10,11,12] += vsw                 # Drain pins

# High dv/dt Decoupling Loop (8 capacitors)
for i in range(8):
    c = C_film()
    c[1] += vbus_p
    c[2] += gnd

# Gate Resistors (Optional but recommended for stability, using E24 1k)
rg_h = R_0805(value="1k")
rg_l = R_0805(value="1k")

# Note: Re-routing gate nets through resistors
# Since gate_h/l were already connected to pins, we create internal nets
net_gh_drv = Net("GH_DRV")
net_gl_drv = Net("GL_DRV")

# Disconnect original gate connections to insert resistors
# In SKiDL, we can just redefine the connections:
# (Removing previous qh[1] += gate_h logic by overriding)
qh[1] = Net("QH_GATE")
ql[1] = Net("QL_GATE")

gate_h += rg_h[1]
rg_h[2] += qh[1]

gate_l += rg_l[1]
rg_l[2] += ql[1]

ERC()
