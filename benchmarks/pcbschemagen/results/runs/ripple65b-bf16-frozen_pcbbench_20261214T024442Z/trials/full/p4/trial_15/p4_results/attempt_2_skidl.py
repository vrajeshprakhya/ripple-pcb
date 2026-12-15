from skidl import *

# ------------------------------------------------------------------
# Signal and power nets
# ------------------------------------------------------------------
line_in  = Net("LINE_IN")     # Line current input (up to 50 A)
isns_iso = Net("ISNS_ISO")    # Isolated analog output (0-3.3 V)
vdd_33   = Net("VDD_33")      # 3.3 V supply
gnd      = Net("GND")         # Ground

# ------------------------------------------------------------------
# Hall-effect current sensor with integrated isolated current path
# and internal amplifier. Output is ratiometric to VDD (0-3.3 V).
# ------------------------------------------------------------------
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += line_in      # IP+  - line current input
u1[4] += gnd          # IP-  - current return path
u1[5] += gnd          # GND  - sensor ground
u1[6] += gnd          # VREF - reference at GND (unidirectional mode)
u1[7] += isn_s_iso    # VOUT - analog output
u1[8] += vdd_33       # VDD  - 3.3 V supply

# ------------------------------------------------------------------
# 100 nF decoupling capacitor between VDD and GND (required for IC)
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vdd_33
c1[2] += gnd

# ------------------------------------------------------------------
# Output RC low-pass filter on ISNS_ISO
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="10k")
r1[1] += u1[7]        # VOUT -> series resistor
r1[2] += isn_s_iso    # series resistor -> ISNS_ISO

c2 = C_0805(value="100nF")
c2[1] += isn_s_iso
c2[2] += gnd

ERC()
