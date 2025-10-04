import time
import asyncio

def tarefa_sincrona(nome, duracao):
    print(f"[SÍNCRONA] {nome} iniciada...")
    time.sleep(duracao)
    print(f"[SÍNCRONA] {nome} concluída!")

def executar_sincrona():
    print("\n" + "="*30)
    print("EXECUÇÃO SÍNCRONA")
    print("="*30)
    
    inicio = time.time()
    tarefa_sincrona("Tarefa 1", 2)
    tarefa_sincrona("Tarefa 2", 2)
    tarefa_sincrona("Tarefa 3", 2)
    tempo_total = time.time() - inicio
    
    print(f"\nTempo total: {tempo_total:.2f} segundos\n")

async def tarefa_assincrona(nome, duracao):
    print(f"[ASSÍNCRONA] {nome} iniciada...")
    await asyncio.sleep(duracao)
    print(f"[ASSÍNCRONA] {nome} concluída!")

async def executar_assincrona():
    print("="*30)
    print("EXECUÇÃO ASSÍNCRONA")
    print("="*30)
    
    inicio = time.time()
    await asyncio.gather(
        tarefa_assincrona("Tarefa 1", 2),
        tarefa_assincrona("Tarefa 2", 2),
        tarefa_assincrona("Tarefa 3", 2)
    )
    tempo_total = time.time() - inicio
    
    print(f"\nTempo total: {tempo_total:.2f} segundos\n")

if __name__ == "__main__":
    print("\nSÍNCRONA vs ASSÍNCRONA\n")
    
    executar_sincrona()
    asyncio.run(executar_assincrona())