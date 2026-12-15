from skidl import *

# ---------- Nets ----------
vdd   = Net("VDD")          # 3.3 V supply input
gnd   = Net("GND")          # Ground
sense = Net("SENSE")        # Monitored input rail
reset = Net("RESET")        # Open-drain reset output

# Internal nodes
sense_div = Net("SENSE_DIV")  # Divider midpoint feeding IC SENSE pin
ct_node   = Net("CT_NODE")    # CT pin node for delay capacitor

# ---------- Passive templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- TPS3808 supervisor ----------
u1 = Part("test", "TPS3808", footprint="test:TPS3808")
u1[1] += reset        # RESET: open-drain output (active low)
u1[2] += gnd          # GND
u1[3] += vdd          # MR: tied high (manual reset disabled)
u1[4] += ct_node      # CT: delay-time programming
u1[5] += sense_div    # SENSE: monitors divided rail
u1[6] += vdd          # VDD: 3.3 V supply

# ---------- Adjustable threshold divider ----------
# V_th = 1.2V * (R1+R2)/R2 = 1.2 * 2.5 = 3.0 V
r1 = R_0805(value="15k")   # SENSE -> divider midpoint
r2 = R_0805(value="10k")   # divider midpoint -> GND
r1[1] += sense
r1[2] += sense_div
r2[1] += sense_div
r2[2] += gnd

# ---------- Delay programming capacitor ----------
# ~120 ms reset delay (C * 1.2V / 100nA)
c_delay = C_0805(value="10nF")
c_delay[1] += ct_node
c_delay[2] += gnd

# ---------- 100 nF IC decoupling ----------
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# ---------- RESET pull-up (open-drain output) ----------
r_reset = R_0805(value="10k")
r_reset[1] += reset
r_reset[2] += vdd

ERC()
