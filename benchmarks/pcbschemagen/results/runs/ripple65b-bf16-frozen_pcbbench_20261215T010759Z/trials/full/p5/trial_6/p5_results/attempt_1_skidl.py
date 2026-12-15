from skidl import *

# ---- Nets ----
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")

# ---- LDO regulator: TLV1117-33 (fixed 3.3V) ----
# Pin 3 = INPUT, Pin 1 = ADJ/GND, Pins 2 & 4 = OUTPUT (parallel)
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[3] += vin      # INPUT  <- 12V
u1[1] += gnd      # ADJ/GND
u1[2] += vout     # OUTPUT_1
u1[4] += vout     # OUTPUT_2 (parallel to OUTPUT_1)

# ---- Capacitor template ----
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Input-side decoupling: 100nF HF + 10uF bulk
c_in_hf  = C_0805(value="100nF")
c_in_bk  = C_0805(value="10uF")
c_in_hf[1] += vin
c_in_hf[2] += gnd
c_in_bk[1] += vin
c_in_bk[2] += gnd

# Output-side decoupling: 100nF HF + 10uF bulk
c_out_hf = C_0805(value="100nF")
c_out_bk = C_0805(value="10uF")
c_out_hf[1] += vout
c_out_hf[2] += gnd
c_out_bk[1] += vout
c_out_bk[2] += gnd

ERC()
