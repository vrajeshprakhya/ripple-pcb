from skidl import *

# --- Nets ---
LINE_IN  = Net("LINE_IN")     # High-voltage line input (current path +)
ISNS_ISO = Net("ISNS_ISO")    # Isolated analog output (0-3.3V)
vdd_33   = Net("VDD_33")      # 3.3V isolated supply
gnd      = Net("GND")         # Isolated supply ground / current path return

# --- Isolated Hall-effect current sensor (integrated shunt + isolation + amplifier) ---
u1 = Part("test", "ACS37010", footprint="test:ACS37010")
u1[1] += LINE_IN        # IP+  : current path input (line side)
u1[4] += gnd            # IP-  : current path return
u1[5] += gnd            # GND  : isolated supply ground
u1[6] += gnd            # VREF : output reference (0V -> 0V offset at 0A)
u1[7] += ISNS_ISO       # VOUT : isolated analog output (0-3.3V)
u1[8] += vdd_33         # VDD  : 3.3V isolated supply

# --- 100nF decoupling for the ACS37010 (VDD to GND) ---
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vdd_33
c1[2] += gnd

ERC()
