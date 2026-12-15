from skidl import *

# --- Nets ---
vin = Net("VIN")
vcc_pri = Net("VCC_PRI")
gnd_pri = Net("GND_PRI")

# Phase outputs
vsw1 = Net("VSW_1")
vsw2 = Net("VSW_2")
vsw3 = Net("VSW_3")

# PWM Inputs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")
pwm_3h = Net("PWM_3_H")
pwm_3l = Net("PWM_3_L")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += Net("NC_BUCK_EN") # Unique NC net to avoid role conflict

# Buck Power Stage
l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
c_out = C_0805(value="100uF")
u_buck[2] += l_buck[1]
l_buck[2] += vcc_pri
vcc_pri += c_out[1]
c_out[2] += gnd_pri

# BOOT Capacitor: Connects BOOT pin to SW pin
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6] # BOOT
c_boot[2] += u_buck[2] # SW

# Feedback divider for 12V
rfb1 = R_0805(value="100k")
rfb2 = R_0805(value="10k")
vcc_pri += rfb1[1]
rfb1[2] += u_buck[4]
u_buck[4] += rfb2[1]
rfb2[2] += gnd_pri

# Decoupling for Buck
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

# --- Half-Bridge Generator ---
def create_half_bridge(phase_num, pwm_h, pwm_l, vsw_net):
    # Isolated Power for this phase
    gnd_sec = Net(f"GND_SEC_{phase_num}")
    vdd_sec = Net(f"VDD_SEC_{phase_num}")
    vee_sec = Net(f"VEE_SEC_{phase_num}")
    
    dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    dcdc[1] += vcc_pri
    dcdc[2] += gnd_pri
    dcdc[7] += vdd_sec
    dcdc[6] += gnd_sec
    dcdc[5] += vee_sec
    
    # Driver
    drv = Part("test", "UCC21710", footprint="test:UCC21710")
    drv[15] += vcc_pri
    drv[9] += gnd_pri
    drv[14] += vcc_pri # Enable
    drv[3] += gnd_pri # COM
    drv[5] += vdd_sec
    drv[8] += vee_sec
    drv[10] += pwm_h
    drv[11] += pwm_l
    
    # Use unique NC nets for each pin to avoid role conflict
    drv[12] += Net(f"NC_DRV{phase_num}_RDY")
    drv[13] += Net(f"NC_DRV{phase_num}_FLT")
    drv[1] += Net(f"NC_DRV{phase_num}_AIN")
    drv[2] += Net(f"NC_DRV{phase_num}_OC")
    drv[7] += Net(f"NC_DRV{phase_num}_CLMP")
    drv[16] += Net(f"NC_DRV{phase_num}_APWM")
    
    # Decoupling for driver VDD
    cd_sec = C_0805(value="100nF")
    cd_sec[1] += vdd_sec
    cd_sec[2] += gnd_sec
    
    # MOSFETs
    q_high = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_low = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    
    q_high[2] += vin
    q_high[3] += vsw_net
    q_low[2] += vsw_net
    q_low[3] += gnd_sec
    
    # Gate Drive Circuitry (Separate On/Off)
    def add_gate_drive(drv_pin, q_gate):
        r_on = R_0805(value="10")
        d_on = D_BAT165()
        r_off = R_0805(value="4.7")
        d_off = D_BAT165()
        
        node_drv = Net()
        drv_pin += node_drv
        
        # Turn-on path
        node_drv += r_on[1]
        r_on[2] += q_gate
        d_on[1] += q_gate # Anode
        d_on[2] += node_drv # Cathode
        
        # Turn-off path
        node_drv += r_off[1]
        r_off[2] += q_gate
        d_off[1] += node_drv # Anode
        d_off[2] += q_gate # Cathode

    add_gate_drive(drv[4], q_high[1]) # OUTH to High Side
    add_gate_drive(drv[6], q_low[1])  # OUTL to Low Side

# Instantiate 3 phases
create_half_bridge(1, pwm_1h, pwm_1l, vsw1)
create_half_bridge(2, pwm_2h, pwm_2l, vsw2)
create_half_bridge(3, pwm_3h, pwm_3l, vsw3)

ERC()
