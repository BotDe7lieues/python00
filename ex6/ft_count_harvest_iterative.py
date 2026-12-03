# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_iterative.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: thais <thais@student.42.fr>                +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/11/28 23:10:00 by thais             #+#    #+#              #
#    Updated: 2026/11/29 16:36:16 by thais            ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_count_harvest_iterative():
    days = int(input("Days until harvest: "))
    current_day = 1
    while current_day <= days:
        print("Day", current_day)
        current_day = current_day + 1
    print("Harvest time!")
