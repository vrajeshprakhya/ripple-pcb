from skidl import *

# ============================================================
# Isolated DC-DC Module: 12V in -> isolated +15V / -9V out
# ============================================================

# ---------- Nets ----------
vin     = Net("VIN")        # 12V primary input
gnd_pri = Net("GND_PRI")    # Primary-side ground (non-isolated)
viso_p  = Net("VISO+")      # Isolated +15V gate-drive rail
viso_n  = Net("VISO-")      # Isolated -9V gate-drive rail
gnd_sec = Net("GND_SEC")    # Isolated secondary ground

# ---------- Primary-side input decoupling ----------
cin = Part("test", "C", value="100nF", footprint="test:C_0805")
cin[1] += vin
cin[2] += gnd_pri

# ---------- Isolated DC/DC converter ----------
# MGJ2D121505SC: 12V input -> isolated bipolar output
iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso[1] += vin        # +VIN  (primary positive input, 12V)
iso[2] += gnd_pri    # -VIN  (primary negative input / primary ground)
iso[7] += viso_p     # +VOUT (secondary positive output -> +15V rail)
iso[6] += gnd_sec    # 0V    (secondary ground reference)
iso[5] += viso_n     # -VOUT (secondary negative output -> -9V rail)

# ---------- Secondary-side output decoupling ----------
cpos = Part("test", "C", value="100nF", footprint="test:C_0805")
cpos[1] += viso_p
cpos[2] += gnd_sec

cneg = Part("test", "C", value="100nF", footprint="test:C_0805")
cneg[1] += viso_n
cneg[2] += gnd_sec

ERC()
