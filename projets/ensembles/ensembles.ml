(*INF201_CHINIAN_DANG_PROJET
CHINIAN Shahrzad
DANG Thi Hai Yen
*)

(* =========Ensemble =========*)

(* ========= Version 1 : type recursif ========= *)
(*Q1*)
type 'a ensemble_v1 = |Vide |Ce of 'a * 'a ensemble_v1

(*Cardinalite d'un ensemble*)
let rec cardinale_v1 (ens: 'a ensemble_v1): int =
  match ens with
  | Vide -> 0
  | Ce(_, rest) -> 1 + cardinale_v1 rest;;

(*Appartenance d'un element a un ensemble*)
let rec appartient_v1 a (ens: 'a ensemble_v1): bool =
  match ens with
  | Vide -> false
  | Ce(x, rest) -> if a = x then true else appartient_v1 a rest;;

(*Inclusion de deux ensemble*)
let rec inclus_v1 (ens1: 'a ensemble_v1) (ens2: 'a ensemble_v1): bool =
  match ens1 with
  | Vide -> true
  | Ce(x, rest) -> appartient_v1 x ens2 && inclus_v1 rest ens2;;

(*Ajout d'un element a un ensemble*)
let ajoute_1 a (ens: 'a ensemble_v1): 'a ensemble_v1 =
  if appartient_v1 a ens then ens else Ce(a, ens);;

(*Suppression d'un element a un ensemble*)
let rec supprime_v1 a (ens: 'a ensemble_v1): 'a ensemble_v1 =
  match ens with
  | Vide -> Vide
  | Ce(x, rest) -> if a = x then supprime_v1 a rest else Ce(x, supprime_v1 a rest);;

(*Egalite de deux ensembles*)
let egaux_v1 (ens1: 'a ensemble_v1) (ens2: 'a ensemble_v1): bool =
  inclus_v1 ens1 ens2 && inclus_v1 ens2 ens1;;

(*Intersection de deux ensembles*)
let rec intersection_v1 (ens1: 'a ensemble_v1) (ens2: 'a ensemble_v1): 'a ensemble_v1 =
  match ens1 with
  | Vide -> Vide
  | Ce(x, rest) -> if appartient_v1 x ens2 then Ce(x, intersection_v1 rest ens2) else intersection_v1 rest ens2;;
  
(*Union de deux ensembles*)
let rec union_v1 (ens1: 'a ensemble_v1) (ens2: 'a ensemble_v1): 'a ensemble_v1 =
  match ens1 with
  | Vide -> ens2
  | Ce(x, rest) ->  union_v1 rest (ajoute_1 x ens2);;

(*Difference de deux ensembles*)
let rec dif_v1 (ens1: 'a ensemble_v1) (ens2: 'a ensemble_v1): 'a ensemble_v1 =
  match ens1 with
  | Vide -> Vide
  | Ce(x, rest) -> if appartient_v1 x ens2 then dif_v1 rest ens2 else Ce(x, dif_v1 rest ens2);;

(*Difference symetrique de deux ensembles*)
let difsym_v1 (ens1: 'a ensemble_v1) (ens2: 'a ensemble_v1): 'a ensemble_v1 =
  union_v1 (dif_v1 ens1 ens2) (dif_v1 ens2 ens1);;

(* ========= Version 2 : liste OCaml ========= *)
(*Q2*)
type 'a ensemble_v2 = 'a list;;

(*Cardinalite d'un ensemble*)
let rec cardinale_v2 ens =
  match ens with
  | [] -> 0
  | _ :: rest -> 1 + cardinale_v2 rest;;

(*Appartenance d'un element a un ensemble*)
let rec appartient_v2 a ens =
  match ens with
  | [] -> false
  | x :: rest -> if a = x then true else appartient_v2 a rest;;

(*Inclusion de deux ensemble*)
let rec inclus_v2 ens1 ens2 =
  match ens1 with
  | [] -> true
  | x :: rest -> appartient_v2 x ens2 && inclus_v2 rest ens2;;

(*Ajout d'un element a un ensemble*)
let ajoute_2 a ens =
  if appartient_v2 a ens then ens else a :: ens;;

(*Suppression d'un element a un ensemble*)
let rec supprime_v2 a ens =
  match ens with
  | [] -> []
  | x :: rest -> if a = x then supprime_v2 a rest else x :: supprime_v2 a rest;;

(*Egalite de deux ensembles*)
let egaux_v2 ens1 ens2 =
  inclus_v2 ens1 ens2 && inclus_v2 ens2 ens1;;

(*Intersection de deux ensembles*)
let rec intersection_v2 ens1 ens2 =
  match ens1 with
  | [] -> []
  | x :: rest -> if appartient_v2 x ens2 then x :: intersection_v2 rest ens2 else intersection_v2 rest ens2;;
  
(*Union de deux ensembles*)
let rec union_v2 ens1 ens2 =
  match ens1 with
  | [] -> ens2
  | x :: rest ->  union_v2 rest (ajoute_2 x ens2);;

(*Difference de deux ensembles*)
let rec dif_v2 ens1 ens2 =
  match ens1 with
  | [] -> []
  | x :: rest -> if appartient_v2 x ens2 then dif_v2 rest ens2 else x :: dif_v2 rest ens2;;

(*Difference symetrique de deux ensembles*)
let difsym_v2 ens1 ens2 =
  union_v2 (dif_v2 ens1 ens2) (dif_v2 ens2 ens1);;

  (* ========= Version 3 : ordre superieur ========= *)
(*Q3*)

(*Cardinalite d'un ensemble*)
let cardinale_v3 ens =
  List.length ens;;

(*Appartenance d'un element a un ensemble*)
let appartient_v3 a ens =
  List.exists (fun x -> x = a) ens;;

(*Inclusion de deux ensemble*)
let inclus_v3 ens1 ens2 =
  List.for_all (fun x -> appartient_v3 x ens2) ens1;;

(*Ajout d'un element a un ensemble*)
let ajoute_3 a ens =
  if appartient_v3 a ens then ens else a :: ens;;

(*Suppression d'un element a un ensemble*)
let supprime_v3 a ens =
  List.filter (fun x -> x <> a) ens;;

(*Egalite de deux ensembles*)
let egaux_v3 ens1 ens2 =
  inclus_v3 ens1 ens2 && inclus_v3 ens2 ens1;;

(*Intersection de deux ensembles*)
let intersection_v3 ens1 ens2 =
  List.filter (fun x -> appartient_v3 x ens1) ens2;; 

(*Union de deux ensembles*)
let union_v3 ens1 ens2 =
  (List.filter (fun x -> not (appartient_v3 x ens1)) ens2) @ (ens1);;

(*Difference de deux ensembles*)
let dif_v3 ens1 ens2 =
  List.filter (fun x -> not (appartient_v3 x ens2)) ens1;;

(*Difference symetrique de deux ensembles*)
let difsym_v3 ens1 ens2 =
  union_v3 (dif_v3 ens1 ens2) (dif_v3 ens2 ens1);;




(* ========= Reusinage: List OCAML et ordre superieur =========*)

type 'a multielement = 'a * int;;
type 'a multiensemble = ('a * int) list;;

let rec cardinale_vv1 multens =
  match multens with
  | [] -> (0,0)
  | (x, n):: rest -> let (k, z) = cardinale_vv1 rest in (k + 1, z + n);;

let rec occurrence_vv1 a multens =
  match multens with
  | [] -> 0
  | (x, n) :: rest -> if x = a then n else occurrence_vv1 a rest;;

let appartient_vv1 (x,n) ens =
  occurrence_vv1 x ens >= n;;

let rec inclus_vv1 multens1 multens2 =
  match multens1 with
  | [] -> true
  | (x::rest) -> appartient_vv1 x multens2 && inclus_vv1 rest multens2;;

let rec ajoute_vv1 (x,n) multens =
 match multens with
 | [] -> [(x,n)]
 | (y,m)::rest ->
     if x=y then (y,m+n)::rest
     else (y,m)::ajoute_vv1 (x,n) rest;;

let rec supprime_vv1 (x,n) multens =
  match multens with
 | [] -> []
 | (y,m)::rest ->
     if x=y then 
      if m > n then (y,m-n)::rest else rest
     else (y,m)::supprime_vv1 (x,n) rest;;

let egaux_vv1 multens1 multens2 =
  inclus_vv1 multens1 multens2 && inclus_vv1 multens2 multens1;;

let rec intersection_vv1 multens1 multens2 =
  match multens1 with
  | [] -> []
  | (x,n) :: rest -> 
    let k = occurrence_vv1 x multens2 in
    if k > 0 then (x, min n k) :: intersection_vv1 rest multens2
    else intersection_vv1 rest multens2;;

let rec union_vv1 multens1 multens2 =
 match multens1 with
 | [] -> multens2
 | (x,n)::rest ->
     union_vv1 rest (ajoute_vv1 (x,n) multens2);;

let rec dif_vv1 multens1 multens2 =
  match multens1 with
  | [] -> []
  | x :: rest -> if appartient_vv1 x multens2 then dif_vv1 rest multens2 else x :: dif_vv1 rest multens2;;

let difsym_vv1 multens1 multens2 =
  union_vv1 (dif_vv1 multens1 multens2) (dif_vv1 multens2 multens1);;
  
let p1 = [('m', 3); ('n', 2)];;
let p2 = [('m', 6); ('n', 1); ('l' ,2)];;
let p3 = [('m', 4); ('n', 2); ('u', 3)];;
inclus_vv1 p1 p2;;
inclus_vv1 p1 p3;;
ajoute_vv1 ('f', 3) p2;;
ajoute_vv1 ('n', 3) p2;;
ajoute_vv1 ('m' , 3) p3;;
supprime_vv1 ('f', 3) p2;;
supprime_vv1 ('n', 1) p1;;
supprime_vv1 ('u' , 2) p3;;
union_vv1 p1 p2;;

(* 5 : CONTREPET *)

(* Q6 *)

type lettre = char;;
type mot = lettre list;;
type phrase = mot list;;

(* Q7 *)

let chaineVmot (ch:string) : char list =
  List.of_seq (String.to_seq ch);;

let cVm : string -> char list =
  chaineVmot;;

(* Q7 *)

let quelle = chaineVmot "quelle";;
let ministre = chaineVmot "ministre";;
let seche = chaineVmot "seche";;
let sinistre = chaineVmot "sinistre";;
let meche = chaineVmot "meche";;

let cstQMS = [ quelle; ministre; seche];;
let cstQSM = [ quelle; sinistre; meche];;
let cst1 = [ quelle; sinistre; meche];;
let cst2 = [ quelle; ministre; meche];;
let phraseVseqstring : phrase -> string list =
  List.map (fun m -> String.of_seq (List.to_seq m));;

let pVs : phrase -> string list =
  phraseVseqstring;;

(* 5.2 *)

type 'a ensemble_v2 = 'a list;;

type dictionnaire = mot ensemble_v2;;

let cst_DICO = [ quelle; ministre; seche; sinistre; meche; cVm "sin"; cVm "min"];;

(* Q11 *)
let rec supprimePrefixeCommun (m1: mot) (m2:mot) :mot*mot =
  match m1, m2 with
  | pr1::fin1, pr2::fin2 when pr1 = pr2 -> supprimePrefixeCommun fin1 fin2
  | _ -> (m1,m2);;

supprimePrefixeCommun quelle quelle;;
supprimePrefixeCommun ministre sinistre;;
supprimePrefixeCommun [] ministre;;

let suffixeEgaux (m1: mot) (m2:mot) :bool =
  match m1, m2 with
  | pr1::fin1, pr2::fin2 -> fin1 = fin2
  | _ -> false;;
  
suffixeEgaux quelle quelle;;
suffixeEgaux ministre sinistre;;
suffixeEgaux [] ministre;;
suffixeEgaux [] [];;

(* Q12 *)

let motsSontContrepet ((m1,m2) :mot*mot) ((m1',m2') :mot*mot) :bool =
  let (s1,s1') = supprimePrefixeCommun m1 m1' in 
  let (s2,s2') = supprimePrefixeCommun m2 m2' in 
  match s1,s1',s2,s2' with
  | l1::_, l1'::_, l2::_, l2'::_ -> (suffixeEgaux s1 s1') && (suffixeEgaux s2 s2') && l1 = l2' && l2 = l1'
  | _ -> false;;

motsSontContrepet (ministre,seche) (sinistre,meche);;
motsSontContrepet (ministre,seche) (meche,sinistre);;

(* Q13 *)

let rec supprimeMotsCommun (p1 :phrase) (p2: phrase) :phrase*phrase =
  match p1, p2 with
  | pr1::fin1, pr2::fin2 when pr1 = pr2 -> supprimeMotsCommun fin1 fin2
  | _ -> (p1,p2);;
supprimeMotsCommun cstQMS cstQSM;;

let supprimeSuffixeCommun (p1 :phrase) (p2: phrase) :phrase*phrase =
  let p1',p2' = supprimeMotsCommun (List.rev p1) (List.rev p2) in (List.rev p1',List.rev p2');;

supprimeSuffixeCommun cst1 cst2;;

let rec dernier s =
  match s with
  | [] -> failwith "Erreur"
  | [a] -> a
  | pr::fin -> dernier fin;;

dernier cst1;;

let rec sans_dernier s =
  match s with
  | [] -> failwith "Erreur"
  | [a] -> []
  | pr::fin -> pr::(milieu fin);;

sans_dernier cst1;;

let milieu s =
  sans_dernier (List.tl s);;

milieu cst1;;

let phrasesSontContrepet (p1 :phrase) (p2: phrase) :bool =
  let f1,f2 = supprimeMotsCommun p1 p2 in
  let r1,r2 = supprimeSuffixeCommun f1 f2 in
  match r1,r2 with
  |[],[] -> false
  | _ ->
    let hd1 = List.hd r1 in
    let hd2 = List.hd r2 in
    let tl1 = dernier r1 in
    let tl2 = dernier r2 in
    let mi1 = milieu r1 in
    let mi2 = milieu r2 in
    motsSontContrepet (hd1,tl1) (hd2,tl2) && mi1 = mi2;;

phrasesSontContrepet cstQMS cstQSM;;
phrasesSontContrepet [[]] cst1;;

(* Q14 *)

let rec decompose (m:mot) : (mot*lettre*mot) list =
  match m with
  |[] -> []
  |pr::fin -> ([], pr, fin) :: List.map (fun (p,l,s) -> (pr::p,l,s)) (decompose fin);;

decompose seche;;

(* Q15 *)

let echange (m1: mot*lettre*mot) (m2: mot*lettre*mot) :((mot*lettre*mot)*(mot*lettre*mot)) =
  let (a1,b1,c1) = m1 in 
  let (a2,b2,c2) = m2 in  
  ((a1,b2,c1),(a2,b1,c2));;

(* Q16 *)

let recompose (p,l,s) = p@[l]@s;;

recompose (['s'],'o',['m';'e']);;

let rec tous_pairs l =
  match l with
  | [] -> []
  | _::[] -> []
  | pr::fin ->
      let pairs = List.map (fun x -> (pr, x)) fin in pairs @(tous_pairs fin);;

tous_pairs [1;2;3;4];;

let rec les_cas_possibles l1 l2 =
  match l1 with
  | [] -> []
  |c1::fn1 -> (List.map (fun c2 -> (c1,c2)) l2)@(les_cas_possibles fn1 l2);;

let remplacer l o1 n1 o2 n2 =
  List.map (fun x ->
    if x = o1 then n1
    else if x = o2 then n2
    else x) l;;

let rec f couples =
    match couples with
    |[] -> []
    | (c1,c2)::fin ->
      let d1 = decompose c1 in
      let d2 = decompose c2 in 
      let cas = les_cas_possibles d1 d2 in
      let nou_couples = List.map (fun (t1, t2) -> let (r1, r2) = echange t1 t2 in (recompose  r1, recompose r2)) cas in nou_couples@(f fin);;

f [(['r';'a';'m';'e'], ['m';'a';'r';'e'])];;

(* let rec index list x =
  match list with
  | [] -> -1
  | pr::fin -> if pr = x then 0 else let i = index fin x in if i = -1 then -1 else i+1;;
index [1;2;3] 4;;

let remplace_index list mot index =
  List.fold_left (fun x -> if x=index ) *)

let contrepeteries (d :dictionnaire) (p:phrase) =
  let couples = tous_pairs p in
  (* let tous_couples = f couples in
  List.filter (fun (c1,c2) -> (appartient_v2 c1 d) &&
   (appartient_v2 c2 d) && (List.length c1 > 1) && (List.length c2 > 1)) tous_couples;;*)

 
List.fold_left (fun acc (c1,c2)-> 
  let cas = les_cas_possibles (decompose c1) (decompose c2)in 
  let nouvelle = List.filter_map (fun (t1,t2)-> 
    let (r1,r2) = echange t1 t2 in
    let nr1 = recompose r1 in
    let nr2 = recompose r2 in
    if (appartient_v2 nr1 d) && (appartient_v2 nr2 d) && (List.length c1 > 1) && (List.length c2 > 1)  then Some(remplacer p c1 nr1 c2 nr2) else None
  )cas in acc @ nouvelle
) [] couples;;

let cst_DICO1 = [ cVm "il"; cVm "y"; cVm "a"; cVm "une"; cVm "rame"; cVm "mare"; cVm "tare"; cVm "mame"; cVm "tame"; cVm "rare"; cVm "et"];;
let pharse1 = [ cVm "il"; cVm "y"; cVm "a"; cVm "une"; cVm "rame"; cVm "une"; cVm "mare"; cVm "et"; cVm "une"; cVm "tare"];;
contrepeteries cst_DICO1 pharse1;;


[['i'; 'l']; ['y']; ['a']; ['u'; 'n'; 'e']; ['r'; 'a'; 'm'; 'e'];
  ['u'; 'n'; 'e']; ['m'; 'a'; 'r'; 'e']; ['e'; 't']; ['u'; 'n'; 'e'];
  ['t'; 'a'; 'r'; 'e']];
[['i'; 'l']; ['y']; ['a']; ['u'; 'n'; 'e']; ['r'; 'a'; 'm'; 'e'];
  ['u'; 'n'; 'e']; ['m'; 'a'; 'r'; 'e']; ['e'; 't']; ['u'; 'n'; 'e'];
  ['t'; 'a'; 'r'; 'e']];
[3]::-1;;

-1::[3];;
@;;
let rec nbAE (l: char list) :int*int = 
  match l with
  |[] -> 0,0
  |t::q -> let na,ne = nbAE q in if t='a' then 1+na,ne else if t='e' then na,1+ne else na,ne;;
nbAE ['a';'e';'a';'e';'e';'i'];;
let pdAE l = let na,ne=nbAE l in na>ne;;
pdAE ['a';'e';'a';'e';'e';'i'];;

let dif l =
  let na,ne = nbAE l in na-ne;;
let pdAE_v1 l = dif l >0;;
(* pdAE_v1 ['a';'e';'a';'e';'e';'i'];;

let max1 x y = if x>=y then x else y;;
let rec maxN l =
  match l with
  |[] -> failwith"erreur"
  |[t] -> t
  |t::q -> max1 t (maxN q);;

maxN [0;4;9;7;4];; *)

let rec maxNN l =
  match l with
  |[] -> failwith "vide"
  | [x] -> x
  | x::rest -> let m = maxNN rest in max x m;;

maxNN [0;4];;

let rec minmax l=
match l with
|[] -> failwith"Erreur"
|[t] -> t,t
|t::q -> let a1,a2 = minmax q in min t a1,max t a2;;

minmax [0;5;9];;
let valJocker = 50;;
let valPetite (c,_) = c;;

let compo f g =g f;;
let f x = x+5;;
let g x = x+2;;
compo f g 10;;
let (>>) f g = compo f g;;
(f 10)>>g;;

let suiv = (+) 1;;
let suiv_V2 x = x+1;;
let plus2 = suiv>>suiv;;
plus2 5;;
let fois2 x = x*2;;
let f1 = fois2>>suiv;;
f1 15;;
let plus x y z = x+y+z;;
let plus_1 = plus 1;;
plus_1 2 3;;

List.fold_left (fun acc x -> x  + acc) 0 [2;3;4];;