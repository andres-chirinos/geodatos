---
type: "Dataset"
title: "Reserva Privada Patrimonio Natural - Superintendencia Agraria"
description: "Declaradas bajo protección del Estado por norma."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_sernap.RPPN_SAgraria"
    title: "Ítem archivado en Archive.org (geobolivia_sernap.RPPN_SAgraria)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Reserva Privada Patrimonio Natural - Superintendencia Agraria"
    alt_label:
      - "sernap:RPPN_SAgraria"
      - "geobolivia_sernap.RPPN_SAgraria"
  distributions:
    - ref: "https://archive.org/download/geobolivia_sernap.RPPN_SAgraria/sernap:RPPN_SAgraria.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 176833
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Reserva Privada Patrimonio Natural - Superintendencia Agraria

Declaradas bajo protección del Estado por norma.

## Ficha técnica

- **Capa original:** `sernap:RPPN_SAgraria`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_sernap.RPPN_SAgraria`](https://archive.org/details/geobolivia_sernap.RPPN_SAgraria)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_sernap.RPPN_SAgraria) (`https://archive.org/details/geobolivia_sernap.RPPN_SAgraria`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
