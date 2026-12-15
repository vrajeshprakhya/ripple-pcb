from skidl import *

# ============================================================
# Isolated DC-DC module: 12V -> +15V / -9V gate-drive rails
# ============================================================

# ---------------- Nets ----------------
vin      = Net("VIN")       # Primary input (12 V)
gnd_pri  = Net("GND_PRI")   # Primary-side ground reference
viso_pos = Net("VISO+")     # Isolated +15 V output rail
viso_neg = Net("VISO-")     # Isolated -9 V output rail
iso_gnd  = Net("ISO_GND")   # Isolated 0 V reference (secondary ground)

# ---------------- Isolated DC/DC converter ----------------
# MGJ2D121505SC: 12V in -> +15V / 0V / -9V out
# Pins: 1=+VIN, 2=-VIN, 5=-VOUT, 6=0V, 7=+VOUT
iso_dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_dcdc[1] += vin        # Primary +VIN
iso_dcdc[2] += gnd_pri    # Primary -VIN
iso_dcdc[7] += viso_pos   # Secondary +VOUT = +15 V
iso_dcdc[6] += iso_gnd    # Secondary 0 V reference
iso_dcdc[5] += viso_neg   # Secondary -VOUT = -9 V

# ---------------- Capacitor template ----------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Primary-side decoupling ----------------
c_in = C_0805(value="100nF")     # Local decoupling
c_in[1] += vin
c_in[2] += gnd_pri

c_in_bulk = C_0805(value="10uF") # Bulk energy storage
c_in_bulk[1] += vin
c_in_bulk[2] += gnd_pri

# ---------------- Secondary +15 V decoupling ----------------
c_pos = C_0805(value="100nF")
c_pos[1] += viso_pos
c_pos[2] += iso_gnd

c_pos_bulk = C_0805(value="10uF")
c_pos_bulk[1] += viso_pos
c_pos_bulk[2] += iso_gnd

# ---------------- Secondary -9 V decoupling ----------------
c_neg = C_0805(value="100nF")
c_neg[1] += viso_neg
c_neg[2] += iso_gnd

c_neg_bulk = C_0805(value="10uF")
c_neg_bulk[1] += viso_neg
c_neg_bulk[2] += iso_gnd

ERC()
