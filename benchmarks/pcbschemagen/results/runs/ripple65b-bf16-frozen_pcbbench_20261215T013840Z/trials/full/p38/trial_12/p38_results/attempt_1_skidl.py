from skidl import *

# ============================================================
# Nets
# ============================================================
vdd    = Net("VDD3V3")   # 3.3V supply
gnd    = Net("GND")      # Ground
txd    = Net("TXD")      # Driver input from host (logic)
rxd    = Net("RXD")      # Receiver output to host (logic)
de_re  = Net("DE_RE")    # Half-duplex direction control (DE + ~RE tied)
a_bus  = Net("A")        # RS-485 non-inverting bus line (output node)
b_bus  = Net("B")        # RS-485 inverting bus line (output node)

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# U1: SP3485 RS-485 half-duplex transceiver
# ============================================================
u1 = Part("test", "SP3485", footprint="test:SP3485")
u1[1] += rxd        # RO  -> RXD
u1[2] += de_re      # ~RE tied to DE_RE (half-duplex)
u1[3] += de_re      # DE  tied to DE_RE
u1[4] += txd        # DI  <- TXD
u1[5] += gnd        # GND
u1[6] += a_bus      # A   -> non-inverting bus line
u1[7] += b_bus      # B   -> inverting bus line
u1[8] += vdd        # VCC = 3.3V

# ============================================================
# C1: 100nF decoupling for SP3485 VCC -> GND
# ============================================================
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ============================================================
# R_TERM: 120 ohm RS-485 characteristic termination (A <-> B)
# ============================================================
r_term = R_0805(value="120")
r_term[1] += a_bus
r_term[2] += b_bus

# ============================================================
# Bus biasing resistors (fail-safe idle state)
#   R_PU: A -> VDD3V3 (560 ohm)
#   R_PD: B -> GND    (560 ohm)
# ============================================================
r_pu = R_0805(value="560")
r_pu[1] += a_bus
r_pu[2] += vdd

r_pd = R_0805(value="560")
r_pd[1] += b_bus
r_pd[2] += gnd

# ============================================================
# U2: TPD4E05U06 ESD protection on A/B bus lines
# ============================================================
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u2[1] += a_bus      # D1+ protects A line
u2[2] += b_bus      # D1- protects B line
u2[3] += gnd        # GND
u2[4] += NC         # D2+ unused
u2[5] += NC         # D2- unused
u2[6] += NC         # NC
u2[7] += NC         # NC
u2[8] += gnd        # GND
u2[9] += NC         # NC
u2[10] += NC        # NC

ERC()
