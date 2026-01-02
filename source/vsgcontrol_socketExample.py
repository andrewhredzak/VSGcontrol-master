import pyvisa
import serial
from VSGdriver import VSGhandler

TEST_PORT = 'COM3'
BAUD_RATE = 115200


# assign smw visa address
RESOURCE_ADDRESS_VSG1 = "TCPIP::192.168.1.99::inst0::INSTR"
#RESOURCE_ADDRESS_VSG2 = "TCPIP::192.168.1.123::inst0::INSTR"
#RESOURCE_ADDRESS_VSG3 = "TCPIP::192.168.1.123::inst0::INSTR"
#RESOURCE_ADDRESS_VSG4 = "TCPIP::192.168.1.123::inst0::INSTR"


# 2. use case data dictionary 
# maybe add BB freq??
USE_CASE = {
    "1a": {"file": "PTSGinputADC_norm3.wv", "freq": 30.75e9},
    "1b": {"file": "testwavefile.wv","freq": 30.00e9},
    "2a": {"file": "noise_test.wv","freq": 29.50e9},
    "2b": {"file": "noise_test.wv","freq": 30.50e9}
}

vec_rootfile = "/var/user/PTSG-DEMO/"  # holds file vectors on smw

# signal map
def update(svgnum,ucase):
    svgnum.load_vector_file(vec_rootfile, USE_CASE[ucase]['file'])
    svgnum.setRFfreq(USE_CASE[ucase]["freq"])
    

SIGNAL_MAP = {b'A':['1a'],b'B':['1b']}


def main():
    
#          +-----------------+
#                |main|
#          +-----------------+

    rm = pyvisa.ResourceManager()
    try:

        SVG1 = VSGhandler(rm, RESOURCE_ADDRESS_VSG1)  # initialize vsg handler object
        #SVG2 = VSGhandler(rm, RESOURCE_ADDRESS_VSG2)
        #SVG3 = VSGhandler(rm, RESOURCE_ADDRESS_VSG3)
        #SVG4 = VSGhandler(rm, RESOURCE_ADDRESS_VSG4)
        print('here2')
        ser_master = serial.Serial(TEST_PORT, BAUD_RATE, timeout=1)

  
    except Exception as e:
        print(f"error: {e}")
    finally:
        '''
        # (If you implemented a close method in your class)
        if 'sg1' in locals(): sg1.close()
        if 'sg2' in locals(): sg2.close()
        rm.close()
        '''
        #  real time signalHandle(SVG1)
    print("listening for master commands")
    while True:
        #print("here44")
        if ser_master.in_waiting > 0:
            print("here55")
            #read byte
            trigger_byte = ser_master.read(1) # read one byte (or more)
            print(f"got thsi byte:", trigger_byte)
            if trigger_byte in SIGNAL_MAP:
                print(f"received {trigger_byte} executing sequence ")
            
            else:
                print(f"unkonwn command received: {trigger_byte}")





if __name__ == "__main__":
    main()

    

    