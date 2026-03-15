class LFSR:
    def __init__(self, key_str: str):
        # Индекс 0 - это ЛЕВО (старший бит, x^35)
        # Индекс 34 - это ПРАВО (младший бит, x^1)
        self.register = [int(b) for b in key_str]
        self.size = 35
        # Отводы для x^35 + x^2 + 1: 35-й бит (индекс 0) и 2-й бит (индекс 33)
        self.taps = [0, 33]

    def _feedback(self) -> int:
        result = 0
        for tap in self.taps:
            result ^= self.register[tap]
        return result

    def next_bit(self) -> int:
        # 1. Выходной бит — самый левый (вылетает при сдвиге влево)
        output = self.register[0]
        
        # 2. Считаем обратную связь
        feedback = self._feedback()
        
        # 3. Сдвиг ВЛЕВО: удаляем левый, новый заходит справа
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
        # XOR: 0^0=0, 1^1=0, 0^1=1, 1^0=1
        res_list.append('1' if b != k else '0')
        
    return "".join(res_list), "".join(stream_list)
