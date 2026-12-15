from skidl import *

# Nets
VDD3V3 = Net("VDD3V3")
GND    = Net("GND")
TXD    = Net("TXD")
RXD    = Net("RXD")
DE_RE  = Net("DE_RE")
A      = Net("A")
B      = Net("B")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- SP3485 transceiver ---
u1 = Part("test", "SP3485", footprint="test:SP3485")
u1[1] += RXD        # RO  -> RXD
u1[2] += DE_RE      # ~RE <- DE_RE
u1[3] += DE_RE      # DE  <- DE_RE
u1[4] += TXD        # DI  <- TXD
u1[5] += GND        # GND
u1[6] += A          # A bus
u1[7] += B          # B bus
u1[8] += VDD3V3     # VCC

# --- Decoupling capacitor ---
c1 = C_0805(value="100nF")
c1[1] += VDD3V3
c1[2] += GND

# --- RS-485 termination (120 ohm across A/B) ---
r_term = R_0805(value="120")
r_term[1] += A
r_term[2] += B

# --- Bus biasing resistors (fail-safe idle state) ---
r_bias_a = R_0805(value="560")
r_bias_a[1] += A
r_bias_a[2] += VDD3V3

r_bias_b = R_0805(value="560")
r_bias_b[1] += B
r_bias_b[2] += GND

# --- ESD protection on bus lines ---
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u2[1] += A          # D1+ -> A
u2[2] += B          # D1- -> B
u2[3] += GND        # GND
u2[4] += NC         # D2+ unused
u2[5] += NC         # D2- unused
u2[6] += NC         # NC
u2[7] += NC         # NC
u2[8] += GND        # GND
u2[9] += NC         # NC
u2[10] += NC        # NC

ERC()
