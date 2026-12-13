---
type: "Dataset"
title: "Reserva Privada Patrimonio Natural - Superintendencia Forestal"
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
    resource: "https://archive.org/details/geobolivia_sernap.RPPN_SForestal"
    title: "Ítem archivado en Archive.org (geobolivia_sernap.RPPN_SForestal)"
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
      es: "Reserva Privada Patrimonio Natural - Superintendencia Forestal"
    alt_label:
      - "sernap:RPPN_SForestal"
      - "geobolivia_sernap.RPPN_SForestal"
  distributions:
    - ref: "https://archive.org/download/geobolivia_sernap.RPPN_SForestal/sernap:RPPN_SForestal.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 73672
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Reserva Privada Patrimonio Natural - Superintendencia Forestal

Declaradas bajo protección del Estado por norma.

## Ficha técnica

- **Capa original:** `sernap:RPPN_SForestal`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_sernap.RPPN_SForestal`](https://archive.org/details/geobolivia_sernap.RPPN_SForestal)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_sernap.RPPN_SForestal) (`https://archive.org/details/geobolivia_sernap.RPPN_SForestal`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
