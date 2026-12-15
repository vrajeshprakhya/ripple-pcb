from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri_logic = Net("GND_PRI_LOGIC")
pwm_pri_h = Net("PWM_PRI_H")
pwm_pri_l = Net("PWM_PRI_L")
pwm_sec_h = Net("PWM_SEC_H")
pwm_sec_l = Net("PWM_SEC_L")
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")
v_12v = Net("V12V")

# Transformer Ports
trans_pri_1 = Net("TRANS_PRI_1")
trans_pri_2 = Net("TRANS_PRI_2")
trans_sec_1 = Net("TRANS_SEC_1")
trans_sec_2 = Net("TRANS_SEC_2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")
MOSFET = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")
DRIVER = Part("test", "UCC21710", TEMPLATE, footprint="test:UCC21710")
DCDC = Part("test", "MGJ2D121505SC", TEMPLATE, footprint="test:MGJ2D121505SC")

# --- Power Supply (VIN to 12V for Logic/Drivers) ---
buck = Part("test", "TPS54302", footprint="test:TPS54302")
buck[3] += vin
buck[1] += gnd_pri_logic
buck[2] += v_12v # Simplified buck output
rfb1 = R_0805(value="100k")
rfb2 = R_0805(value="10k")
buck[4] += rfb1[1]
rfb1[2] += rfb2[1]
rfb2[2] += gnd_pri_logic
c_boot = C_0805(value="100nF")
c_boot[1] += buck[6]
c_boot[2] += v_12v
c_out = C_0805(value="10uF")
c_out[1] += v_12v
c_out[2] += gnd_pri_logic
buck[5] += NC

# --- Helper Function for Gate Drive ---
def apply_gate_drive(drv_pin, q_gate_pin):
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7")
    d_on = D_SOD123()
    d_off = D_SOD123()
    
    # Path 1: Driver -> R_on -> Gate
    drv_pin += r_on[1]
    r_on[2] += q_gate_pin
    
    # Path 2: Driver -> D_off -> R_off -> Gate
    drv_pin += d_off[1]
    d_off[2] += r_off[1]
    r_off[2] += q_gate_pin
    
    # Path 3: Gate -> D_on -> Driver (for turn-off bypass)
    q_gate_pin += d_on[1]
    d_on[2] += drv_pin

# --- Primary Bridge ---
# Leg A
gnd_pri_a = Net("GND_PRI_A")
vdd_pri_a = Net("VDD_PRI_A")
u_pri_a = DRIVER()
u_pri_a[15] += v_12v
u_pri_a[9] += gnd_pri_logic
u_pri_a[5] += vdd_pri_a
u_pri_a[3] += gnd_pri_a
u_pri_a[10] += pwm_pri_h
u_pri_a[11] += pwm_pri_l
u_pri_a[14] += v_12v
C_0805(value="100nF")[1] += vdd_pri_a
C_0805(value="100nF")[2] += gnd_pri_a

q_pri_ah = MOSFET()
q_pri_al = MOSFET()
q_pri_ah[2] += vin
q_pri_ah[3] += Net("MID_PRI_A")
q_pri_al[2] += Net("MID_PRI_A")
q_pri_al[3] += gnd_pri_logic
apply_gate_drive(u_pri_a[4], q_pri_ah[1])
apply_gate_drive(u_pri_a[6], q_pri_al[1])

# Leg B
gnd_pri_b = Net("GND_PRI_B")
vdd_pri_b = Net("VDD_PRI_B")
u_pri_b = DRIVER()
u_pri_b[15] += v_12v
u_pri_b[9] += gnd_pri_logic
u_pri_b[5] += vdd_pri_b
u_pri_b[3] += gnd_pri_b
u_pri_b[10] += pwm_pri_h
u_pri_b[11] += pwm_pri_l
u_pri_b[14] += v_12v
C_0805(value="100nF")[1] += vdd_pri_b
C_0805(value="100nF")[2] += gnd_pri_b

q_pri_bh = MOSFET()
q_pri_bl = MOSFET()
q_pri_bh[2] += vin
q_pri_bh[3] += Net("MID_PRI_B")
q_pri_bl[2] += Net("MID_PRI_B")
q_pri_bl[3] += gnd_pri_logic
apply_gate_drive(u_pri_b[4], q_pri_bh[1])
apply_gate_drive(u_pri_b[6], q_pri_bl[1])

# --- Primary Side Power Path ---
c_block = C_FILM(value="1uF")
l_series = Inductor_power()
Net("MID_PRI_A") += c_block[1]
c_block[2] += l_series[1:6]
l_series[7:12] += trans_pri_1
Net("MID_PRI_B") += trans_pri_2

# --- Secondary Bridge ---
# Leg A
gnd_sec_a = Net("GND_SEC_A")
vdd_sec_a = Net("VDD_SEC_A")
u_sec_a = DRIVER()
u_sec_a[15] += v_12v
u_sec_a[9] += gnd_pri_logic
u_sec_a[5] += vdd_sec_a
u_sec_a[3] += gnd_sec_a
u_sec_a[10] += pwm_sec_h
u_sec_a[11] += pwm_sec_l
u_sec_a[14] += v_12v
C_0805(value="100nF")[1] += vdd_sec_a
C_0805(value="100nF")[2] += gnd_sec_a

q_sec_ah = MOSFET()
q_sec_al = MOSFET()
q_sec_ah[2] += trans_sec_1
q_sec_ah[3] += Net("MID_SEC_A")
q_sec_al[2] += Net("MID_SEC_A")
q_sec_al[3] += vsw_1
apply_gate_drive(u_sec_a[4], q_sec_ah[1])
apply_gate_drive(u_sec_a[6], q_sec_al[1])

# Leg B
gnd_sec_b = Net("GND_SEC_B")
vdd_sec_b = Net("VDD_SEC_B")
u_sec_b = DRIVER()
u_sec_b[15] += v_12v
u_sec_b[9] += gnd_pri_logic
u_sec_b[5] += vdd_sec_b
u_sec_b[3] += gnd_sec_b
u_sec_b[10] += pwm_sec_h
u_sec_b[11] += pwm_sec_l
u_sec_b[14] += v_12v
C_0805(value="100nF")[1] += vdd_sec_b
C_0805(value="100nF")[2] += gnd_sec_b

q_sec_bh = MOSFET()
q_sec_bl = MOSFET()
q_sec_bh[2] += trans_sec_2
q_sec_bh[3] += Net("MID_SEC_B")
q_sec_bl[2] += Net("MID_SEC_B")
q_sec_bl[3] += vsw_2
apply_gate_drive(u_sec_b[4], q_sec_bh[1])
apply_gate_drive(u_sec_b[6], q_sec_bl[1])

# --- Isolated Power Supplies ---
dcdc_pri_a = DCDC()
dcdc_pri_a[1] += v_12v
dcdc_pri_a[2] += gnd_pri_logic
dcdc_pri_a[7] += vdd_pri_a
dcdc_pri_a[6] += gnd_pri_a
dcdc_pri_a[5] += gnd_pri_a

dcdc_pri_b = DCDC()
dcdc_pri_b[1] += v_12v
dcdc_pri_b[2] += gnd_pri_logic
dcdc_pri_b[7] += vdd_pri_b
dcdc_pri_b[6] += gnd_pri_b
dcdc_pri_b[5] += gnd_pri_b

dcdc_sec_a = DCDC()
dcdc_sec_a[1] += v_12v
dcdc_sec_a[2] += gnd_pri_logic
dcdc_sec_a[7] += vdd_sec_a
dcdc_sec_a[6] += gnd_sec_a
dcdc_sec_a[5] += gnd_sec_a

dcdc_sec_b = DCDC()
dcdc_sec_b[1] += v_12v
dcdc_sec_b[2] += gnd_pri_logic
dcdc_sec_b[7] += vdd_sec_b
dcdc_sec_b[6] += gnd_sec_b
dcdc_sec_b[5] += gnd_sec_b

# Mark unused pins
for drv in [u_pri_a, u_pri_b, u_sec_a, u_sec_b]:
    drv[2, 7, 12, 13, 16] += NC

ERC()
