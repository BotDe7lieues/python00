# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_count_harvest_recursive.py                      :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: thais <thais@student.42.fr>                +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/11/28 23:17:33 by thais             #+#    #+#              #
#    Updated: 2026/11/29 15:05:00 by thais            ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

def ft_count_harvest_iterative():
	days = int(input("Days until harvest: "))

	def _count(current_day):
		if current_day > days:
			print("Harvest time!")
			return;
		print("Day", current_day)
		_count(current_day + 1)
		
	_count(1)