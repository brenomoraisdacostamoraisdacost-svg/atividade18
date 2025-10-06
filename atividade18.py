# Crie um dicionário chamado notas com as chaves: Matemática, Português, História. Atribua valores (notas) e exiba a média.

notas = {'Matemática': float(input("Digite a nota de matematica: ")), 'Português': float(input("Digite a nota de portugues: ")), 'História': float(input("Digite a nota de historia: "))}
media = (notas['Matemática'] + notas['Português'] + notas['História']) /3
print(f"Sua media será: {media:.2f}")