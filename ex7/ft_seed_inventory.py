# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_seed_inventory.py                               :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: thais <thais@student.42.fr>                +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/11/28 23:20:21 by thais             #+#    #+#              #
#    Updated: 2026/11/29 16:37:40 by thais            ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:#signifie que la fonciton ne retourne rien, pas obligé de l'écrire.
    name = seed_type.capitalize()#fonction qui met la première lettre en maj
    if unit == "packets":
        print(f"{name} seeds: {quantity} packets available")
    elif unit == "grams":
        print(f"{name} seeds: {quantity} grams total")
    elif unit == "area":
        print(f"{name} seeds: covers {quantity} square meters")
#ft_seed_inventory("tomato", 5, "grams")
#en gros, f avant le "" du print permet d'insérer des variables
#directement à l'intérieur du texte. 