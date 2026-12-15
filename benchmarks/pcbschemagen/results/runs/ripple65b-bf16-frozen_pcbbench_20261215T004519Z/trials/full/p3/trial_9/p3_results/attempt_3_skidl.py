from skidl import *

# ---------------- Nets ----------------
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vout = Net("VOUT")
vdd  = Net("VDD")
gnd  = Net("GND")

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Differential amplifier resistors ----------------
# R1 = R3 = 10k  (input legs)
# R2 = R4 = 6.8k (feedback / reference legs)  ->  Gain = 6.8k/10k = 0.68
r1 = R_0805(value="10k")     # VINP -> +IN
r2 = R_0805(value="6.8k")    # VREF -> +IN
r3 = R_0805(value="10k")     # VINN -> -IN
r4 = R_0805(value="6.8k")    # VOUT -> -IN (feedback)

# ---------------- Decoupling capacitor ----------------
c1 = C_0805(value="100nF")

# ---------------- Op-amp ----------------
u1 = Part("test", "OPA328", footprint="test:OPA328")

# ---------------- Connections ----------------
# Non-inverting input network
vinp += r1[1]
r1[2] += u1[3]      # +IN

vref += r2[1]
r2[2] += u1[3]      # +IN

# Inverting input network (with feedback from output)
vinn += r3[1]
r3[2] += u1[4]      # -IN

vout += r4[1]
r4[2] += u1[4]      # -IN

# Op-amp power and output
u1[1] += vout       # OUT
u1[2] += gnd        # V-
u1[5] += vdd        # V+

# Decoupling: VDD -> GND right at the op-amp
c1[1] += vdd
c1[2] += gnd

ERC()
