class LFSR:
    def __init__(self, key_str: str):
        self.register = [int(b) for b in key_str]
        self.size = 35
        self.taps = [0, 33]

    def _feedback(self) -> int:
        result = 0
        for tap in self.taps:
            result ^= self.register[tap]
        return result

    def next_bit(self) -> int:
        output = self.register[0]
        
        feedback = self._feedback()
        
        self.register.pop(0)          
        self.register.append(feedback) 
        
        return output

def encrypt_decrypt(bits: str, key: str) -> tuple:
    lfsr = LFSR(key)
    
    res_list = []
    stream_list = []
    
    for b in bits:
        k = str(lfsr.next_bit())
        stream_list.append(k)
        res_list.append('1' if b != k else '0')
        
    return "".join(res_list), "".join(stream_list)
