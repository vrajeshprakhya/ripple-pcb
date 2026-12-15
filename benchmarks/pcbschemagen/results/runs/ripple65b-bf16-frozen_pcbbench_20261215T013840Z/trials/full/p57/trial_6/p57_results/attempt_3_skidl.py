from skidl import *

# ===================== Nets =====================
vdd    = Net("VDD")        # 12 V input
gnd    = Net("GND")
step   = Net("STEP")       # MCU step clock input
dir    = Net("DIR")        # MCU direction input
vmot   = Net("VMOT")       # Regulated motor supply rail
sw     = Net("SW")         # TPS54302 switch node

a1     = Net("A1")         # Motor coil A terminal 1
a2     = Net("A2")         # Motor coil A terminal 2
b1     = Net("B1")         # Motor coil B terminal 1
b2     = Net("B2")         # Motor coil B terminal 2

# ===================== Templates =====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ===================== TPS54302 Buck Regulator =====================
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[3] += vdd               # VIN  (12 V)
u1[1] += gnd               # GND
u1[2] += sw                # SW   (switch node)

# Bootstrap capacitor: BOOT <-> SW
c_boot = C_0805(value="100nF")
c_boot[1] += u1[6]         # BOOT
c_boot[2] += sw

# Buck inductor: SW -> VMOT
l1 = L_0805(value="10uH")
l1[1] += sw
l1[2] += vmot

# Feedback divider: Vout = 0.8V * (R1 + R2) / R2  (~11.8 V)
r_fb_top = R_0805(value="100k")
r_fb_bot = R_0805(value="6.8k")
r_fb_top[1] += vmot
r_fb_top[2] += u1[4]       # FB
r_fb_bot[1] += u1[4]
r_fb_bot[2] += gnd

# Enable divider: EN = 12V * 10k/(10k+10k) = 6 V  (> 1.30 V, enabled)
r_en_top = R_0805(value="10k")
r_en_bot = R_0805(value="10k")
r_en_top[1] += vdd
r_en_top[2] += u1[5]       # EN
r_en_bot[1] += u1[5]
r_en_bot[2] += gnd

# Decoupling for TPS54302 (VIN <-> GND)
c_tps = C_0805(value="100nF")
c_tps[1] += vdd
c_tps[2] += gnd

# ===================== DRV8825 Stepper Driver =====================
drv = Part("test", "DRV8825", footprint="test:DRV8825")
drv[8] += vmot             # VMOT  (motor supply)
drv[1] += gnd              # GND   (charge pump ground)
drv[7] += gnd              # GND   (device ground)

# MCU control interface
drv[15] += step            # STEP
drv[16] += dir             # DIR

# Motor outputs
drv[3] += a2               # A2  (bridge A output 2)
drv[4] += a1               # A1  (bridge A output 1)
drv[5] += b1               # B1  (bridge B output 1)
drv[6] += b2               # B2  (bridge B output 2)

# Control pins
drv[9]  += gnd             # ~EN  (active low -> enabled)
drv[2]  += NC              # FLT  (open-drain fault, unused)
drv[10] += vmot            # M0   (1/16 microstep: all high)
drv[11] += vmot            # M1
drv[12] += vmot            # M2
drv[13] += vmot            # ~RST (active low -> out of reset)
drv[14] += vmot            # ~SLP (active low -> out of sleep)

# Decoupling for DRV8825 (VMOT <-> GND)
c_drv = C_0805(value="100nF")
c_drv[1] += vmot
c_drv[2] += gnd

# Bulk capacitance on the motor rail
c_bulk = C_0805(value="10uF")
c_bulk[1] += vmot
c_bulk[2] += gnd

ERC()
