from skidl import *

# Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Power Rails
vcc_logic = Net("VCC_LOGIC") # 12V from Buck
vdd_hs = Net("VDD_HS")       # Isolated +15V High Side
gnd_hs = Net("GND_HS")       # Isolated 0V High Side
vee_hs = Net("VEE_HS")       # Isolated -VOUT High Side
vdd_ls = Net("VDD_LS")       # Isolated +15V Low Side
gnd_ls = Net("GND_LS")       # Isolated 0V Low Side
vee_ls = Net("VEE_LS")       # Isolated -VOUT Low Side

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
# Simplified buck output: assume external inductor/cap for VCC_LOGIC
u_buck[2] += vcc_logic 
u_buck[4] += vcc_logic # Feedback simplified for schematic logic
u_buck[6] += NC 
c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vcc_logic
c_buck_dec[2] += gnd_pri

# --- Isolated Gate Power ---
# High Side Power
iso_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs[1] += vcc_logic
iso_hs[2] += gnd_pri
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_hs

# Low Side Power
iso_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_ls[1] += vcc_logic
iso_ls[2] += gnd_pri
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_ls

# --- Gate Driver ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_logic
u_drv[9] += gnd_pri
u_drv[14] += vcc_logic # Enable
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[2] += NC
u_drv[1] += NC
u_drv[7] += NC
u_drv[12] += NC
u_drv[13] += NC
u_drv[16] += NC

# Driver Power Connections (Simplified: UCC21710 has one VDD/VEE pair for outputs)
# In a real half-bridge, we use separate drivers or a bootstrap. 
# Given the components, we map the isolated rails to the driver.
u_drv[5] += vdd_hs
u_drv[8] += vee_hs
u_drv[3] += gnd_hs

c_drv_dec = C_0805(value="100nF")
c_drv_dec[1] += vdd_hs
c_drv_dec[2] += gnd_hs

# --- MOSFETs ---
# High Side
q_hs = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_hs[9,10,11,12,13,14,15,16] += vin
q_hs[1,2,3,4,5,6] += Net("SW_NODE")
q_hs[7] += gnd_hs

# Low Side
q_ls = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_ls[9,10,11,12,13,14,15,16] += Net("SW_NODE")
q_ls[1,2,3,4,5,6] += gnd_pri
q_ls[7] += gnd_ls

# --- Gate Resistor Networks (Turn-on / Turn-off) ---
def add_gate_drive(drv_pin, mos_gate_pin):
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7k")
    d_off = D_SOD123()
    
    drv_pin += r_on[1]
    drv_pin += d_off[1]
    r_on[2] += mos_gate_pin
    d_off[2] += r_off[1]
    r_off[2] += mos_gate_pin

add_gate_drive(u_drv[4], q_hs[8]) # OUTH -> HS Gate
# Note: UCC21710 is a dual output driver. For the low side, we'd typically use 
# another driver or the OUTL pin.
add_gate_drive(u_drv[6], q_ls[8]) # OUTL -> LS Gate

# --- LLC Resonant Tank ---
c_res = Part("test", "C_film", footprint="test:C_film")
l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")

# Series path: SW_NODE -> C_res -> L_res -> Xfmr Pri1
Net("SW_NODE") += c_res[1]
c_res[2] += l_res[1,2,3,4,5,6]
l_res[7,8,9,10,11,12] += xfmr[1,2,3]

# Xfmr Pri2 to DC midpoint (GND_PRI for this topology)
xfmr[4,5,6] += gnd_pri

# Transformer Secondary
xfmr[7,8,9] += vsw_1
xfmr[10,11,12] += vsw_2

ERC()
