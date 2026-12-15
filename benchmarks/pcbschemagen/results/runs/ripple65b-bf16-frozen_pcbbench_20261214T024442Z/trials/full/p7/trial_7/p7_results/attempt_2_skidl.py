from skidl import *

# ============================================================
#  Isolated DC-DC Module: 12V in -> +15V / -9V isolated rails
# ============================================================

# ---------- Nets ----------
vin      = Net("VIN")       # 12 V input
gnd_pri  = Net("GND_PRI")   # Primary-side (input) ground reference
gnd_sec  = Net("GND_SEC")   # Secondary 0V reference (isolated domain)
viso_pos = Net("VISO+")     # Isolated +15 V output rail
viso_neg = Net("VISO-")     # Isolated -9 V output rail

# ---------- Isolated DC/DC converter ----------
# MGJ2D121505SC: 12V input -> +15V / -9V isolated output
# Pins: 1=+VIN, 2=-VIN, 5=-VOUT, 6=0V, 7=+VOUT
iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso[1] += vin            # Primary +VIN
iso[2] += gnd_pri        # Primary -VIN
iso[5] += viso_neg       # Secondary -VOUT  (-9 V)
iso[6] += gnd_sec        # Secondary 0V     (isolated reference)
iso[7] += viso_pos       # Secondary +VOUT  (+15 V)

# ---------- Decoupling / bulk capacitors ----------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Primary-side supply decoupling (100nF across +VIN / -VIN)
c_pri = C_0805(value="100nF")
c_pri[1] += vin
c_pri[2] += gnd_pri

# Secondary +15V rail decoupling (100nF across +VOUT / 0V)
c_pos = C_0805(value="100nF")
c_pos[1] += viso_pos
c_pos[2] += gnd_sec

# Secondary -9V rail decoupling (100nF across -VOUT / 0V)
c_neg = C_0805(value="100nF")
c_neg[1] += viso_neg
c_neg[2] += gnd_sec

# Bulk capacitance on secondary rails for transient response
c_bulk_pos = C_0805(value="10uF")
c_bulk_pos[1] += viso_pos
c_bulk_pos[2] += gnd_sec

c_bulk_neg = C_0805(value="10uF")
c_bulk_neg[1] += viso_neg
c_bulk_neg[2] += gnd_sec

ERC()
