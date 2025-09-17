% Calculator

% Addition
calculate(add, X, Y, Result) :-
    Result is X + Y.

% Subtraction
calculate(sub, X, Y, Result) :-
    Result is X - Y.

% Multiplication
calculate(mul, X, Y, Result) :-
    Result is X * Y.

% Division
calculate(div, X, Y, Result) :-
    Y \= 0,
    Result is X / Y.

% Modulus
calculate(mod, X, Y, Result) :-
    Y \= 0,
    Result is X mod Y.

% Power
calculate(pow, X, Y, Result) :-
    Result is X ** Y.

% Square root (only if X is non-negative)
calculate(sqrt, X, Result) :-
    X >= 0,
    Result is sqrt(X).

% Absolute value
calculate(abs, X, Result) :-
    Result is abs(X).

% Maximum of two numbers
calculate(max, X, Y, Result) :-
    Result is max(X, Y).

% Minimum of two numbers
calculate(min, X, Y, Result) :-
    Result is min(X, Y).