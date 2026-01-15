"""
Manipulation de listes d'entiers lues depuis un fichier CSV.
"""

#### Imports et définition des variables globales

FILENAME = "listes.csv"

#### Fonctions secondaires

def read_data(filename):
    """Retourne le contenu du fichier <filename>.

    Chaque ligne du fichier contient une liste d'entiers.
    On retourne une liste de listes d'entiers.
    """
    data = []

    with open(filename, mode="r", encoding="utf8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            # gestion virgule ou point-virgule
            if ";" in line:
                parts = line.split(";")
            else:
                parts = line.split(",")

            row = [int(x) for x in parts]
            data.append(row)

    return data



def get_list_k(data, k):
    """Retourne la k-ième liste de data."""
    return data[k]


def get_first(l):
    """Retourne le premier élément de la liste l."""
    return l[0]


def get_last(l):
    """Retourne le dernier élément de la liste l."""
    return l[-1]


def get_max(l):
    """Retourne le maximum de la liste l."""
    return max(l)


def get_min(l):
    """Retourne le minimum de la liste l."""
    return min(l)


def get_sum(l):
    """Retourne la somme des éléments de la liste l."""
    return sum(l)


#### Fonction principale

def main():
    """Exécute les tests simples de lecture et manipulation des listes."""

    data = read_data(FILENAME)

    for i, l in enumerate(data):
        print(i, l)

    k = 37
    print(k, get_list_k(data, k))


if __name__ == "__main__":
    main()
