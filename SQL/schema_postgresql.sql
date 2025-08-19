/*==============================================================*/
/* DBMS name:      PostgreSQL 8                                 */
/* Created on:     18/08/2025 05:01:29                          */
/*==============================================================*/

-- Supprimer les tables si elles existent (utile pour ré-exécuter le script)

drop table IF EXISTS clients cascade;
drop table IF EXISTS commandes cascade;
drop table IF EXISTS detailcommande cascade;
drop table IF EXISTS paiement cascade;
drop table IF EXISTS produits cascade;

/*==============================================================*/
/* Table: clients                                               */
/*==============================================================*/
create table clients (
   id_client             serial                ,
   nom_client           varchar(50)       not null,
   email                varchar(50)       not null,
   ville                varchar(50)                ,
   date_inscription      date                 ,
   constraint pk_clients primary key (id_client)
);

/*==============================================================*/
/* Table: produits                                              */
/*==============================================================*/
create table produits (
   id_produit            serial                ,
   nom_produit           varchar(50)                ,
   categorie            varchar(50)                ,
   prix                 decimal(10,2)        check(prix>0),
   constraint pk_produits primary key (id_produit)
);

/*==============================================================*/
/* Table: commandes                                             */
/*==============================================================*/
create table commandes (
   id_commande           serial                ,
   id_client             integer                ,
   date_commande         date                 ,
   statut               varchar(50)                ,
   constraint pk_commandes primary key (id_commande),
   constraint fk_commande_passer_clients foreign key (id_client)
      references clients (id_client)
);


/*==============================================================*/
/* Table: detailcommande                                        */
/*==============================================================*/
create table detailcommande (
   id_detail             serial                ,
   id_commande           integer                ,
   id_produit            integer               ,
   quantite             integer           check (quantite>0),
   prix_unitaire         decimal(10,2)        check(prix_unitaire>0),
   constraint pk_detailcommande primary key (id_detail),
   constraint fk_detailcommande_produits foreign key (id_produit)
      references produits (id_produit),
 constraint fk_detailcommande_commande foreign key (id_commande)
      references commandes (id_commande)
);


/*==============================================================*/
/* Table: paiement                                              */
/*==============================================================*/
create table paiement (
   id_paiement           serial                ,
   id_commande           integer                ,
   mode_paiement         varchar(50)                ,
   date_paiement         date                 ,
   montant_paiement      decimal(10,2)             ,
   constraint pk_paiement primary key (id_paiement),
   constraint fk_paiement_commande foreign key (id_commande)
      references commandes (id_commande)
);



