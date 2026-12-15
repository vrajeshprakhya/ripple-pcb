from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vin      = Net("VIN")        # 12 V input
gnd      = Net("GND")        # Primary-side ground
vin_f    = Net("VIN_F")      # Filtered 12 V after series damping resistor
viso_pos = Net("VISO+")      # Isolated +15 V rail
viso_neg = Net("VISO-")      # Isolated -9 V rail
viso_gnd = Net("VISO_GND")   # Isolated 0 V reference (secondary ground)

# ------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Input damping network (10 ohm series + 100 nF decoupling)
# ------------------------------------------------------------------
r_in = R_0805(value="10")
r_in[1] += vin
r_in[2] += vin_f

c_in = C_0805(value="100nF")
c_in[1] += vin_f
c_in[2] += gnd

# ------------------------------------------------------------------
# Isolated DC-DC converter: 12 V -> isolated +15 V / -9 V
#   pin 1 = +VIN, pin 2 = -VIN
#   pin 7 = +VOUT (+15 V), pin 6 = 0 V, pin 5 = -VOUT (-9 V)
# ------------------------------------------------------------------
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin_f      # +VIN
u1[2] += gnd        # -VIN
u1[7] += viso_pos   # +VOUT = +15 V
u1[6] += viso_gnd   # 0 V reference
u1[5] += viso_neg   # -VOUT = -9 V

# ------------------------------------------------------------------
# Secondary-side decoupling: 100 nF on +15 V and on -9 V rails
# ------------------------------------------------------------------
c_pos = C_0805(value="100nF")
c_pos[1] += viso_pos
c_pos[2] += viso_gnd

c_neg = C_0805(value="100nF")
c_neg[1] += viso_neg
c_neg[2] += viso_gnd

ERC()
