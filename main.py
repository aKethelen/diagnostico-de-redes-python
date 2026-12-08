import platform
import subprocess

print("=" * 40)
print("    DIAGNÓSTICO DE REDES - PYTHON")
print("=" * 40)

destino = input("Digite um IP ou domínio: ").strip()

if not destino:
    print("Erro: informe um destino.")
else:
    sistema = platform.system()
    parametro = "-n" if sistema == "Windows" else "-c"

    print(f"\nTestando conexão com {destino}...\n")

    try:
        resultado = subprocess.run(
            ["ping", parametro, "4", destino],
            check=False,
            capture_output=True,
            text=True,
            errors="replace",
            timeout=15,
        )

        print(resultado.stdout)

        if resultado.returncode == 0:
            print("Teste concluído: houve resposta ao ping.")
        else:
            print("Não foi possível obter resposta ao ping.")

    except subprocess.TimeoutExpired:
        print("O teste demorou mais que o esperado.")
    except FileNotFoundError:
        print("Comando ping não encontrado.")
