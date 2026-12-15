from skidl import *

# ---------- Nets (power rails + ground domains) ----------
vin        = Net("VIN")        # 12 V primary input
gnd_pri    = Net("GND_PRI")    # Primary-side ground (input return)
viso_pos   = Net("VISO+")      # Isolated +15 V rail
viso_neg   = Net("VISO-")      # Isolated -9 V rail
gnd_iso    = Net("GND_ISO")    # Isolated secondary ground (0 V reference)

# ---------- Passive templates ----------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- Isolated DC/DC (MGJ2D121505SC: 12V in -> +15V / 0V / -9V out) ----------
iso_dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_dcdc[1] += vin        # Pin 1: +VIN  (Primary +VIN)
iso_dcdc[2] += gnd_pri    # Pin 2: -VIN  (Primary -VIN / primary GND)
iso_dcdc[7] += viso_pos   # Pin 7: +VOUT (Secondary +VOUT -> VISO+ = +15V)
iso_dcdc[6] += gnd_iso    # Pin 6: 0V    (Secondary 0V -> isolated GND)
iso_dcdc[5] += viso_neg   # Pin 5: -VOUT (Secondary -VOUT -> VISO- = -9V)

# ---------- Primary-side input decoupling ----------
# 100 nF high-frequency decoupling (per IC rule)
c_in_hf = C_0805(value="100nF")
c_in_hf[1] += vin
c_in_hf[2] += gnd_pri

# 10 uF bulk decoupling for transient / ripple headroom
c_in_bulk = C_0805(value="10uF")
c_in_bulk[1] += vin
c_in_bulk[2] += gnd_pri

# ---------- Secondary-side output decoupling ----------
# +15V rail: 100 nF HF + 10 uF bulk
c_pos_hf  = C_0805(value="100nF")
c_pos_hf[1]  += viso_pos
c_pos_hf[2]  += gnd_iso

c_pos_bulk = C_0805(value="10uF")
c_pos_bulk[1] += viso_pos
c_pos_bulk[2] += gnd_iso

# -9V rail: 100 nF HF + 10 uF bulk
c_neg_hf  = C_0805(value="100nF")
c_neg_hf[1]  += viso_neg
c_neg_hf[2]  += gnd_iso

c_neg_bulk = C_0805(value="10uF")
c_neg_bulk[1] += viso_neg
c_neg_bulk[2] += gnd_iso

ERC()
