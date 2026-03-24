import random

# Classe que representa um processo
class Process:
    def __init__(self, id: int, size: int):
        self.id = id  # Identificador único do processo
        self.size = size  # Tamanho do processo em bytes
        self.position = None  # Posição inicial e final na memória (será definida durante a alocação)

    def set_position(self, start: int, end: int):
        """Define a posição do processo na memória."""
        self.position = (start, end)

# Classe que representa um bloco de memória
class MemoryBlock:
    def __init__(self, address: str, size: int):
        self.address = address  # Endereço do bloco (identificador único)
        self.size = size  # Tamanho do bloco em bytes
        self.status = 'free'  # Status do bloco: 'free' (livre) ou 'occupied' (ocupado)
        self.process_id = None  # ID do processo que ocupa o bloco (se houver)

    def set_status(self, status: str):
        """Define o status do bloco."""
        self.status = status

# Classe que representa a memória do sistema
class Memory:
    def __init__(self, size: int):
        self.size = size  # Tamanho total da memória em bytes
        self.blocks = []  # Lista de blocos de memória
        self.total_processes_size = 0  # Tamanho total dos processos alocados
        self.total_free_memory = size  # Tamanho total da memória livre
        self.total_occupied_memory = 0  # Tamanho total da memória ocupada
        self.create_memory_blocks()  # Cria os blocos de memória

    def create_hexadecimal_address(self):
        """Gera um endereço hexadecimal aleatório para um bloco de memória."""
        return '#' + ''.join(random.choices('0123456789ABCDEF', k=6))

    def create_memory_blocks(self):
        """Cria os blocos de memória."""
        for i in range(self.size):
            self.blocks.append(MemoryBlock(self.create_hexadecimal_address(), 1))

    def allocate_memory(self, process: Process):
        """Aloca memória para um processo."""
        start = None
        free_blocks = 0

        # Procura por blocos livres consecutivos para alocar o processo
        for i, block in enumerate(self.blocks):
            if block.status == 'free':
                if start is None:
                    start = i  # Marca o início de uma sequência de blocos livres
                free_blocks += 1

                # Se encontrou blocos livres suficientes para o processo
                if free_blocks >= process.size:
                    end = start + process.size - 1
                    process.set_position(start, end)  # Define a posição do processo

                    # Marca os blocos como ocupados
                    for j in range(start, end + 1):
                        self.blocks[j].set_status('occupied')
                        self.blocks[j].process_id = process.id

                    # Atualiza os totais de memória
                    self.total_processes_size += process.size
                    self.total_occupied_memory += process.size
                    self.total_free_memory -= process.size
                    print(f"Processo {process.id} alocado da posição {start} a {end}.")
                    return True
            else:
                # Reinicia a contagem de blocos livres se encontrar um bloco ocupado
                start = None
                free_blocks = 0

        # Se não houver memória suficiente, o processo fica na fila de espera
        print(f"Processo {process.id} não pode ser alocado. Memória insuficiente.")
        return False

    def report_memory(self):
        """Exibe um relatório da memória."""
        print("\n--- Relatório de Memória ---")
        print(f"Tamanho total da memória: {self.size} bytes")
        print(f"Tamanho total dos processos alocados: {self.total_processes_size} bytes")
        print(f"Tamanho total da memória livre: {self.total_free_memory} bytes")
        print(f"Tamanho total da memória ocupada: {self.total_occupied_memory} bytes")
        print("Blocos de memória:")
        for block in self.blocks:
            print(f"Endereço: {block.address}, Status: {block.status}, Processo ID: {block.process_id}")

# Exemplo de uso
if __name__ == "__main__":
    # Cria uma memória de 1024 bytes
    memory = Memory(1024)

    # Cria alguns processos com tamanhos aleatórios
    processes = [
        Process(1, 500),  # Processo 1 com 500 bytes
        Process(2, 300),  # Processo 2 com 300 bytes
        Process(3, 400),  # Processo 3 com 400 bytes
    ]

    # Tenta alocar os processos na memória
    for process in processes:
        memory.allocate_memory(process)

    # Exibe o relatório da memória
    memory.report_memory()