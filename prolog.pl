% Simple Prolog Expert System: Animal Identification
% ---------------------------------------------------
% This program identifies an animal based on its characteristics.

% Facts
mammal(tiger).
mammal(elephant).
mammal(whale).
bird(sparrow).
bird(penguin).
fish(shark).
fish(goldfish).

% Rules for properties
has_fur(X) :- mammal(X).
has_feathers(X) :- bird(X).
lives_in_water(X) :- fish(X).
can_fly(X) :- bird(X), X \= penguin.
lays_eggs(X) :- bird(X); fish(X).

% Rules for identification
is_animal(X) :- mammal(X); bird(X); fish(X).

% Queries to try:
% ?- has_fur(tiger).
% ?- can_fly(sparrow).
% ?- lives_in_water(shark).
% ?- lays_eggs(penguin).
% ?- is_animal(elephant).