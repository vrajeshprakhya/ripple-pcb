from skidl import *

# ============================================================
#  Isolated DC-DC module:  12 V in  ->  +15 V / -9 V isolated out
# ============================================================

# ---------------- Nets ----------------
vin      = Net("VIN")        # 12 V primary input
gnd      = Net("GND")        # Primary (non-isolated) ground
viso_pos = Net("VISO+")      # Isolated +15 V output rail
viso_neg = Net("VISO-")      # Isolated -9 V output rail
gnd_iso  = Net("GND_ISO")    # Isolated 0 V reference (secondary ground)

# ---------------- Templates ----------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Isolated DC/DC converter ----------------
# MGJ2D121505SC: 12 V in -> isolated +15 V / 0 V / -9 V out
iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso[1] += vin        # Pin 1: +VIN  (primary +12 V)
iso[2] += gnd        # Pin 2: -VIN  (primary ground)
iso[7] += viso_pos   # Pin 7: +VOUT (isolated +15 V)
iso[6] += gnd_iso    # Pin 6: 0V    (isolated reference)
iso[5] += viso_neg   # Pin 5: -VOUT (isolated -9 V)

# ---------------- Primary-side input decoupling ----------------
c_in = C_0805(value="100nF")
c_in[1] += vin
c_in[2] += gnd

# ---------------- Secondary-side output decoupling ----------------
# Decouple +VOUT rail
c_pos = C_0805(value="100nF")
c_pos[1] += viso_pos
c_pos[2] += gnd_iso

# Decouple -VOUT rail
c_neg = C_0805(value="100nF")
c_neg[1] += viso_neg
c_neg[2] += gnd_iso

ERC()
