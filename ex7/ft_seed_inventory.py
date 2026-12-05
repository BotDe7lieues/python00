#signifie que la fonciton ne retourne rien, pas obligé de l'écrire.
def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
#fonction qui met la première lettre en maj
    name = seed_type.capitalize()
    if unit == "packets":
        print(f"{name} seeds: {quantity} packets available")
    elif unit == "grams":
        print(f"{name} seeds: {quantity} grams total")
    elif unit == "area":
        print(f"{name} seeds: covers {quantity} square meters")
    else:
        print("Unknown unit type")

ft_seed_inventory("tomato", 5, "grams")
#en gros, f avant le "" du print permet d'insérer des variables
#directement à l'intérieur du texte. git 