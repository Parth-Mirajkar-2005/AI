% gender
male(a).
male(c).
male(e).
female(b).
female(d).
female(g).
female(f).

% parent
parent(a, c).
parent(a, d).
parent(b, c).
parent(b, d).
parent(c, g).
parent(d, f).
parent(e, f).

% father(X, Y): X is father of Y
father(X, Y):- parent(X, Y), male(X).

% mother(X, Y): X is mother of Y
mother(X, Y):- parent(X, Y), female(X).

% grandfather(X, Y): X is grandfather of Y
grandfather(X, Y):- parent(X, Z), parent(Z, Y), male(X).

% grandmother(X, Y): X is grandmother of Y
grandmother(X, Y):- parent(X, Z), parent(Z, Y), female(X).

% sibling(X, Y): X is sibling of Y
sibling(X, Y):- parent(Z, X), parent(Z, Y), X\=Y.
