:- dynamic cliente/4, compra/4.

% cliente(Id, Edad, EsEmpleado(si/no), ComprasDelMes)
% medicamento(Nombre, Tipo) -> venta_libre | bajo_receta
% compra(IdCompra, IdCliente, Medicamento, PresentaReceta(si/no))

medicamento(paracetamol, venta_libre).
medicamento(ibuprofeno,  venta_libre).
medicamento(loratadina,  venta_libre).
medicamento(amoxicilina, bajo_receta).
medicamento(losartan,    bajo_receta).
medicamento(metformina,  bajo_receta).

adulto_mayor(C) :- cliente(C, Edad, _, _), Edad > 60.
empleado(C)     :- cliente(C, _, si, _).

% Regla 3: venta libre sin receta
excepcion(M, R) :- medicamento(M, venta_libre), R == no.

% Regla 2: el empleado siempre tiene descuento base
descuento_base(Id) :-
    compra(Id, C, _, _),
    empleado(C).

% Reglas 1 y 3: no empleado
descuento_base(Id) :-
    compra(Id, C, M, R),
    \+ empleado(C),
    (   R == si
    ;   adulto_mayor(C),
        \+ excepcion(M, R)
    ).

% Regla 4
descuento_adicional(Id) :-
    descuento_base(Id),
    compra(Id, C, _, _),
    cliente(C, _, _, N),
    N > 5.

resultado(Id, base_mas_adicional) :- descuento_adicional(Id), !.
resultado(Id, base)               :- descuento_base(Id), !.
resultado(_, ninguno).
