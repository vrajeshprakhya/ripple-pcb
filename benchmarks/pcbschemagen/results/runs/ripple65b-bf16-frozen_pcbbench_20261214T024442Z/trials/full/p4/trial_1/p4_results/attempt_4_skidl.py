from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
line_in  = Net("LINE_IN")     # 50 A line current input
isns_iso = Net("ISNS_ISO")    # isolated 0-3.3 V analog output
vdd_pri  = Net("VDD_PRI")     # 3.3 V primary supply
gnd_pri  = Net("GND_PRI")     # primary ground (line side)
vdd_sec  = Net("VDD_SEC")     # isolated 3.3 V secondary supply
gnd_sec  = Net("GND_SEC")     # isolated secondary ground

# ------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# U1: AMC1350 - isolated current shunt monitor (barrier + amp inside)
# ------------------------------------------------------------------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd_pri      # VDD1  primary supply
u1[2] += line_in      # INP   current path +
u1[3] += gnd_pri      # INN   current path -
u1[4] += gnd_pri      # GND1  primary ground
u1[5] += gnd_sec      # GND2  secondary ground (isolated)
u1[6] += gnd_sec      # OUTN  differential output -  -> isolated GND (single-ended)
u1[7] += isn_s_iso    # OUTP  differential output +  -> ISNS_ISO
u1[8] += vdd_sec      # VDD2  secondary supply (isolated)

# ------------------------------------------------------------------
# U2: NXE1S0303MC - isolated DC/DC 3.3V -> 3.3V
# ------------------------------------------------------------------
u2 = Part("test", "NXE1S0303MC", footprint="test:NXE1S0303MC")
u2[1] += gnd_pri      # -VIN  primary negative
u2[3] += vdd_pri      # +VIN  primary positive
u2[7] += gnd_sec      # -VOUT secondary negative
u2[8] += vdd_sec      # +VOUT secondary positive
u2[14] += NC          # NC

# ------------------------------------------------------------------
# Decoupling: 100 nF on every IC supply pin pair
# ------------------------------------------------------------------
# AMC1350 primary side (VDD1 - GND1)
c1 = C_0805(value="100nF")
c1[1] += vdd_pri
c1[2] += gnd_pri

# AMC1350 secondary side (VDD2 - GND2)
c2 = C_0805(value="100nF")
c2[1] += vdd_sec
c2[2] += gnd_sec

# NXE1S0303MC primary input (+VIN - -VIN)
c3 = C_0805(value="100nF")
c3[1] += vdd_pri
c3[2] += gnd_pri

# NXE1S0303MC secondary output (+VOUT - -VOUT)
c4 = C_0805(value="100nF")
c4[1] += vdd_sec
c4[2] += gnd_sec

ERC()
