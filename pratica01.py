# 1
import pandas as pd

df = pd.read_csv("datasets/alunos_notas.csv")


# 2
def calculo_media(Nota1, Nota2, Nota3, Nota4):
    return (Nota1 + Nota2 + Nota3 + Nota4) / 4.0


df["Media"] = calculo_media(df["Nota1"], df["Nota2"], df["Nota3"], df["Nota4"])

# 3
alunos_aprovados = df[(df["Media"] >= 7.0) & (df["Frequencia"] >= 75)]["Nome"].tolist()

# print(alunos_aprovados)

# 4
reprovados_nota = df[df["Media"] < 7.0]
reprovados_frequencia = df[df["Frequencia"] < 75]

# print("Qtd. reprovados por nota:", len(reprovados_nota))
# print("Qtd. reprovados por frequencia:", len(reprovados_frequencia))


# 5


def calcular_situacao(Nota1, Nota2, Nota3, Nota4, Frequencia):
    media = (Nota1 + Nota2 + Nota3 + Nota4) / 4.0

    if media >= 7.0 and Frequencia >= 75:
        return "Aprovado"
    elif media < 7.0 and Frequencia >= 75:
        return "Reprovado por Nota"
    elif media >= 7.0 and Frequencia < 75:
        return "Reprovado por Frequência"
    else:
        return "Reprovado por Nota e Frequência"


df["Situacao"] = df.apply(
    lambda linha: calcular_situacao(
        linha["Nota1"],
        linha["Nota2"],
        linha["Nota3"],
        linha["Nota4"],
        linha["Frequencia"],
    ),
    axis=1,
)

# print(df["Situacao"])

# 6
media_acima_de_8 = df[df["Media"] >= 8.0]

# nenhum aluno com media acima de 8
# print(media_acima_de_8)

# 7
dicionario_disciplinas = df.groupby("Disciplina")["Media"].mean().to_dict()

# print(dicionario_disciplinas)

# 8
# posicao no dataframe que possui a maior media
indice_maior_nota = df["Media"].idxmax()
aluno_maior_media = df.loc[indice_maior_nota, ["Nome", "Media"]]

indice_menor_nota = df["Media"].idxmin()
aluno_menor_media = df.loc[indice_menor_nota, ["Nome", "Media"]]

# print(aluno_maior_media)
# print(aluno_menor_media)


# 9
def relatorio_turma(df):
    media_turma = df["Media"].mean()
    maior_media = df["Media"].max()
    menor_media = df["Media"].min()

    qtd_aprovados = ((df["Media"] >= 7.0) & (df["Frequencia"] >= 75)).sum()
    qtd_reprovados = ((df["Media"] < 7.0) & (df["Frequencia"] < 75)).sum()

    return {
        "media_turma": media_turma,
        "maior_media": maior_media,
        "menor_media": menor_media,
        "qtd_aprovados": qtd_aprovados,
        "qtd_reprovados": qtd_reprovados,
    }


# print(relatorio_turma(df))

# 10
# list(map(lambda x: x * 2, numeros))

lista_medias = list(
    map(
        lambda Nota1, Nota2, Nota3, Nota4: (Nota1 + Nota2 + Nota3 + Nota4) / 4.0,
        df["Nota1"],
        df["Nota2"],
        df["Nota3"],
        df["Nota4"],
    )
)

# print(len(lista_medias))


# 11
# pra usar o dataframe como uma lista de dicionarios
registros = df.to_dict("records")

disciplina = "Historia"

alunos_disciplina = list(
    filter(lambda aluno: aluno["Disciplina"] == disciplina, registros)
)

# print(alunos_disciplina)

# 12
path = "./resultado_alunos.txt"

with open(path, "a") as f:
    df_string = df[["Nome", "Media", "Situacao"]].to_string(index=False)
    f.write(df_string)
