from skidl import *

# ============================================================
# Isolated DC-DC module: 12V in -> isolated +15V / -9V out
# ============================================================

# ---------------- Nets ----------------
vin      = Net("VIN")        # 12V primary input
gnd_pri  = Net("GND_PRI")    # Primary-side ground (non-isolated)
viso_pos = Net("VISO+")      # Isolated +15V rail
viso_neg = Net("VISO-")      # Isolated -9V rail
gnd_sec  = Net("GND_SEC")    # Isolated 0V reference (secondary ground)

# ---------------- Isolated DC-DC converter ----------------
# MGJ2D121505SC: 12V input -> isolated +15V / -9V output
# Purpose-built for isolated gate-driver secondary supplies.
iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso[1] += vin        # +VIN  (primary +12V)
iso[2] += gnd_pri    # -VIN  (primary ground)
iso[5] += viso_neg   # -VOUT (-9V isolated rail)
iso[6] += gnd_sec    # 0V    (isolated reference / secondary ground)
iso[7] += viso_pos   # +VOUT (+15V isolated rail)

# ---------------- Primary-side input decoupling ----------------
c_in_100n = Part("test", "C", value="100nF", footprint="test:C_0805")
c_in_100n[1] += vin
c_in_100n[2] += gnd_pri

c_in_10u = Part("test", "C", value="10uF", footprint="test:C_0805")
c_in_10u[1] += vin
c_in_10u[2] += gnd_pri

# ---------------- +15V rail decoupling ----------------
c_pos_100n = Part("test", "C", value="100nF", footprint="test:C_0805")
c_pos_100n[1] += viso_pos
c_pos_100n[2] += gnd_sec

c_pos_10u = Part("test", "C", value="10uF", footprint="test:C_0805")
c_pos_10u[1] += viso_pos
c_pos_10u[2] += gnd_sec

# ---------------- -9V rail decoupling ----------------
c_neg_100n = Part("test", "C", value="100nF", footprint="test:C_0805")
c_neg_100n[1] += gnd_sec
c_neg_100n[2] += viso_neg

c_neg_10u = Part("test", "C", value="10uF", footprint="test:C_0805")
c_neg_10u[1] += gnd_sec
c_neg_10u[2] += viso_neg

ERC()
