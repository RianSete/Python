from collections import deque

class Processo:
    def __init__(self, nome, tempo_execucao):
        self.nome = nome
        self.tempo_execucao = tempo_execucao
        self.tempo_restante = tempo_execucao

def escalonamento_round_robin(processos, quantum):
    fila = deque(processos)
    tempo_total = 0
    
    print(f"Iniciando Round Robin (Quantum = {quantum})\n")
    print("-" * 40)
    
    while fila:
        p = fila.popleft()
        
        # Define quanto tempo o processo vai rodar neste turno
        tempo_uso = min(p.tempo_restante, quantum)
        
        print(f"[Tempo {tempo_total:02d}] Processo {p.nome} executando por {tempo_uso}s...")
        
        p.tempo_restante -= tempo_uso
        tempo_total += tempo_uso
        
        if p.tempo_restante > 0:
            print(f"  > {p.nome} não terminou. Voltando para o fim da fila.")
            fila.append(p)
        else:
            print(f"  > {p.nome} CONCLUÍDO.")
            
    print("-" * 40)
    print(f"Escalonamento finalizado em {tempo_total} segundos.")

# --- Configuração da Aula ---
if __name__ == "__main__":
    # Criando alguns processos de exemplo
    lista_processos = [
        Processo("P1", 10),
        Processo("P2", 4),
        Processo("P3", 7)
    ]
    
    # Definindo o Quantum
    quantum_escolhido = 3
    
    escalonamento_round_robin(lista_processos, quantum_escolhido)