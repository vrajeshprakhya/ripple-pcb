from skidl import *

# ------------------------------------------------------------------
# Nets / Power rails
# ------------------------------------------------------------------
vin    = Net("VIN")       # 12V input
gnd    = Net("GND")       # Primary (non-isolated) ground
viso_p = Net("VISO+")     # Isolated +15V output
viso_n = Net("VISO-")     # Isolated -9V output
gnd_sec = Net("GND_SEC")  # Isolated secondary ground reference (0V)

# ------------------------------------------------------------------
# Input decoupling (primary side of the isolated DC/DC)
# ------------------------------------------------------------------
c_in = Part("test", "C", value="100nF", footprint="test:C_0805")
c_in[1] += vin
c_in[2] += gnd

c_in_bulk = Part("test", "C", value="10uF", footprint="test:C_0805")
c_in_bulk[1] += vin
c_in_bulk[2] += gnd

# ------------------------------------------------------------------
# Isolated DC/DC converter: 12V in -> isolated +15V / 0V / -9V out
#   Pin 1 = +VIN   Pin 2 = -VIN
#   Pin 5 = -VOUT  Pin 6 = 0V     Pin 7 = +VOUT
# ------------------------------------------------------------------
u1 = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u1[1] += vin        # +VIN (primary)
u1[2] += gnd        # -VIN (primary ground)
u1[7] += viso_p     # +VOUT = +15V isolated rail
u1[6] += gnd_sec    # 0V    = isolated ground reference
u1[5] += viso_n     # -VOUT = -9V isolated rail

# ------------------------------------------------------------------
# Output decoupling on the isolated rails (VDD/GND pairs)
# ------------------------------------------------------------------
c_p = Part("test", "C", value="100nF", footprint="test:C_0805")
c_p[1] += viso_p
c_p[2] += gnd_sec

c_n = Part("test", "C", value="100nF", footprint="test:C_0805")
c_n[1] += viso_n
c_n[2] += gnd_sec

# Bulk capacitance for gate-drive transient current
c_p_bulk = Part("test", "C", value="10uF", footprint="test:C_0805")
c_p_bulk[1] += viso_p
c_p_bulk[2] += gnd_sec

c_n_bulk = Part("test", "C", value="10uF", footprint="test:C_0805")
c_n_bulk[1] += viso_n
c_n_bulk[2] += gnd_sec

ERC()
