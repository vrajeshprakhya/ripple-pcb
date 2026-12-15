from skidl import *

# Nets
vin = Net("VIN")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Power Rails
vcc_12v = Net("VCC_12V") # Logic supply
gnd_pri = Net("GND_PRI")
vdd_drv = Net("VDD_DRV")
vee_drv = Net("VEE_DRV")
gnd_drv = Net("GND_DRV")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# 1. Isolated Power Supply for Gate Driver
iso_dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_dcdc[1] += vcc_12v
iso_dcdc[2] += gnd_pri
iso_dcdc[7] += vdd_drv
iso_dcdc[6] += gnd_drv
iso_dcdc[5] += vee_drv

# 2. Gate Driver
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_12v
u_drv[9] += gnd_pri
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[14] += vcc_12v # Enable
u_drv[5] += vdd_drv
u_drv[8] += vee_drv
u_drv[3] += gnd_drv

# Decoupling for Driver
c_drv_vcc = C_0805(value="100nF")
c_drv_vcc[1] += vcc_12v
c_drv_vcc[2] += gnd_pri
c_drv_vdd = C_0805(value="100nF")
c_drv_vdd[1] += vdd_drv
c_drv_vdd[2] += gnd_drv

# 3. Half-Bridge MOSFETs
q_hi = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_lo = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_hi[2] += vin
q_lo[3] += gnd_drv
sw_node = Net("SW_NODE")
q_hi[3] += sw_node
q_lo[2] += sw_node

# 4. Gate Drive Circuitry (Separate Turn-on/off)
def add_gate_drive(drv_pin, mos_gate):
    r_on = R_0805(value="10")
    r_off = R_0805(value="2.2")
    d_on = Part("test", "D", footprint="test:BAT165") # Anode to Gate, Cathode to Drv
    d_off = Part("test", "D", footprint="test:BAT165") # Anode to Drv, Cathode to Gate
    
    # Turn-on path: Drv -> R_on -> Gate
    drv_pin += r_on[1]
    r_on[2] += mos_gate
    # Turn-off path: Drv -> R_off -> Gate
    drv_pin += r_off[1]
    r_off[2] += mos_gate
    
    # Diodes to bypass resistors for speed control
    d_on[1] += mos_gate
    d_on[2] += drv_pin
    d_off[1] += drv_pin
    d_off[2] += mos_gate

add_gate_drive(u_drv[4], q_hi[1]) # OUTH to High-side Gate
add_gate_drive(u_drv[6], q_lo[1]) # OUTL to Low-side Gate

# 5. LLC Resonant Tank
c_res = Part("test", "C_film", footprint="test:C_film")
l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")

sw_node += c_res[1]
c_res[2] += l_res[1,2,3,4,5,6] # All Terminal A pins
l_res[7,8,9,10,11,12] += Net("T_PRI_1") # All Terminal B pins

# 6. Transformer
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr[1,2,3] += Net("T_PRI_1")
xfmr[4,5,6] += gnd_drv # Midpoint/Return
xfmr[7,8,9] += vsw_1
xfmr[10,11,12] += vsw_2

# 7. Logic Power (Buck)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vcc_12v # Assuming input is 12V for the buck to regulate further or stabilize
u_buck[1] += gnd_pri
u_buck[2] += Net("BUCK_SW")
u_buck[5] += NC
# Simplified buck output to vcc_12v (self-powered logic rail)
u_buck[2] += R_0805(value="1k")[1] # Dummy load/filter
u_buck[4] += R_0805(value="10k")[1] # Feedback dummy

c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vcc_12v
c_buck_dec[2] += gnd_pri

# Unused Driver Pins
u_drv[2] += NC # OC
u_drv[7] += NC # CLMPI
u_drv[12] += NC # RDY
u_drv[13] += NC # FLT
u_drv[16] += NC # APWM

ERC()
