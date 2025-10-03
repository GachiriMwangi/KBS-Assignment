5: Using Prolog, create a family lineage. It must have four levels, 20 facts, and different relationships:

% Facts: Parent-child relationships
parent(john, mary).
parent(john, michael).
parent(susan, mary).
parent(susan, michael).
parent(mary, alice).
parent(mary, daniel).
parent(mary, lucy).
parent(robert, alice).
parent(robert, daniel).
parent(robert, lucy).
parent(michael, sophie).
parent(michael, ethan).
parent(linda, sophie).
parent(linda, ethan).
parent(alice, emily).
parent(alice, jack).
parent(david, emily).
parent(david, jack).
parent(lucy, tom).
parent(james, tom).

% Facts: Spouse relationships
spouse(john, susan).
spouse(susan, john).
spouse(mary, robert).
spouse(robert, mary).
spouse(michael, linda).
spouse(linda, michael).
spouse(alice, david).
spouse(david, alice).
spouse(lucy, james).
spouse(james, lucy).

% Rules for relationships

% Grandparent relationship
grandparent(X, Y) :-
    parent(X, Z),
    parent(Z, Y).

% Sibling relationship
sibling(X, Y) :-
    parent(P, X),
    parent(P, Y),
    X \= Y.

% Uncle/Aunt relationship
uncle_or_aunt(X, Y) :-
    sibling(X, P),
    parent(P, Y).

% Cousin relationship
cousin(X, Y) :-
    parent(P1, X),
    parent(P2, Y),
    sibling(P1, P2).

% Ancestor relationship (recursive)
ancestor(X, Y) :-
    parent(X, Y).
ancestor(X, Y) :-
    parent(X, Z),
    ancestor(Z, Y).


Relationships:

grandparent(X,Y): X is a parent of Y if X is a parent of Y's parent.
sibling(X,Y): X and Y are siblings if they share a parent.
uncle_or_aunt(X,Y):X is an aunt/uncle of Y if X is a sibling of Y's parents.
cousin(X,Y): X and Y are cousins if their parents are siblings.
ancestors(X,Y): X is an ancestor of Y if X is a parent of Y or recursively a parent of an ancestor of Y.



% Example Queries

% 1. Who are the grandparents of Emily?
% ?- grandparent(G, emily).

% 2. Are Alice and Daniel siblings?
% ?- sibling(alice, daniel).

% 3. Who are the uncles or aunts of Tom?
% ?- uncle_or_aunt(U, tom).

% 4. Are Sophie and Emily cousins?
% ?- cousin(sophie, emily).

% 5. Is John an ancestor of Jack?
% ?- ancestor(john, jack).

Family Tree:
level one: john and susan
level two: mary,michael,Robert and Linda
level three: Alice,Daniel,Lucy, Sophie,ethan and tom
level four: Emily, Jack
