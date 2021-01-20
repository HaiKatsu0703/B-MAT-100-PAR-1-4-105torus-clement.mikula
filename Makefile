##
## EPITECH PROJECT, 2020
## makefile
## File description:
## task01
##

SRC	=	src/105.py

OBJ	=	$(SRC)

NAME =	105torus

all:
	cp --o $(OBJ) $(NAME)

clean:
	rm $(NAME)
	rm -f *.o
	rm -f *.c~
	rm -f *.~
	rm -f *.h~
	rm -f *.gcno
	rm -f *.gcda

fclean: clean

re: fclean
