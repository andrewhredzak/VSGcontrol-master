import pyvisa
from VSGdriver import VSGhandler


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

        #rtlcommands
        SVG1.load_vector_file(vec_rootfile, USE_CASE['1b']['file'])
        SVG1.setRFfreq(USE_CASE["1a"]["freq"])
        SVG1.setBBoffset("95e6")


  
    except Exception as e:
        print(f"error: {e}")
    finally:
        '''
        # (If you implemented a close method in your class)
        if 'sg1' in locals(): sg1.close()
        if 'sg2' in locals(): sg2.close()
        rm.close()
        '''




if __name__ == "__main__":
    main()

    

    