% Facts:

% bike(Name, Price).
bike(a, 1000).
bike(b, 2000).
bike(c, 3000).
bike(d, 2000).
bike(e, 3000).

% Rules:

% cheaper_than(Bike1, Bike2): Bike1 is cheaper than Bike2
cheaper_than(B1, B2) :-
    bike(B1, P1),
    bike(B2, P2),
    P1 < P2.

% costlier_than(Bike1, Bike2): Bike1 is costlier than Bike2
costlier_than(B1, B2) :-
    bike(B1, P1),
    bike(B2, P2),
    P1 > P2.

% same_price(Bike1, Bike2): Both bikes have same price
same_price(B1, B2) :-
    bike(B1, P1),
    bike(B2, P2),
    P1 =:= P2.

% affordable(Bike1, Bike2): bike with list prise
affordable(B1):-
    bike(B1, P1), 
    P1 =< 2500.