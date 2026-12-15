from skidl import *

# ===================== Nets =====================
PWM     = Net("PWM")      # 3.3V PWM input
VCC1    = Net("VCC1")     # Primary 3.3V supply
VCC2    = Net("VCC2")     # Secondary +15V (isolated)
VEE2    = Net("VEE2")     # Secondary -9V  (isolated)
OUT     = Net("OUT")      # Gate drive output node
gnd_pri = Net("GND_PRI")  # Primary ground
gnd_sec = Net("GND_SEC")  # Isolated secondary ground

# ===================== Parts =====================
# Isolated single-channel gate driver
u1 = Part("test", "UCC5390E", footprint="test:UCC5390E")

# Isolated bipolar DC/DC (+15V / 0V / -9V)
iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")

# Gate resistor
r_gate = Part("test", "R", value="10k", footprint="test:R_0805")

# Decoupling capacitors (100nF per IC supply pair)
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")  # UCC5390E primary
c2 = Part("test", "C", value="100nF", footprint="test:C_0805")  # UCC5390E secondary
c3 = Part("test", "C", value="100nF", footprint="test:C_0805")  # DC/DC primary
c4 = Part("test", "C", value="100nF", footprint="test:C_0805")  # DC/DC secondary

# ===================== Connections =====================
# ---- UCC5390E (isolated gate driver) ----
u1[1] += VCC1      # VCC1  primary supply (3.3V)
u1[2] += PWM       # IN+   PWM input
u1[3] += gnd_pri   # IN-   single-ended: tied to GND1
u1[4] += gnd_pri   # GND1  primary ground
u1[5] += VCC2      # VCC2  secondary +15V
u1[6] += r_gate[1] # OUT   -> gate resistor
u1[7] += gnd_sec   # GND2  secondary ground (0V ref)
u1[8] += VEE2      # VEE2  secondary -9V

# ---- Isolated bipolar DC/DC ----
iso[1] += VCC1     # +VIN  primary +3.3V
iso[2] += gnd_pri  # -VIN  primary ground
iso[5] += VEE2     # -VOUT secondary -9V
iso[6] += gnd_sec  # 0V    secondary ground
iso[7] += VCC2     # +VOUT secondary +15V

# ---- Gate resistor ----
r_gate[2] += OUT   # gate resistor -> OUT (gate node)

# ---- Decoupling ----
c1[1] += VCC1      # UCC5390E primary: VCC1 -> GND1
c1[2] += gnd_pri

c2[1] += VCC2      # UCC5390E secondary: VCC2 -> GND2
c2[2] += gnd_sec

c3[1] += VCC1      # DC/DC primary: +VIN -> -VIN
c3[2] += gnd_pri

c4[1] += VCC2      # DC/DC secondary: +VOUT -> 0V
c4[2] += gnd_sec

ERC()
