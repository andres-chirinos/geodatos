---
type: "Dataset"
title: "Localización geográfica oficinas derechos reales, 2017"
description: "Este mapa muestra la ubicación de las oficinas de Derechos Reales a nivel nacional. Elaborado por el Consejo de la Magistratura, con datos actualizados a marzo de 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_c_magistratura.ddrr_bolivia"
    title: "Ítem archivado en Archive.org (geobolivia_c_magistratura.ddrr_bolivia)"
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
      es: "Localización geográfica oficinas derechos reales, 2017"
    alt_label:
      - "c_magistratura:ddrr_bolivia"
      - "geobolivia_c_magistratura.ddrr_bolivia"
  distributions:
    - ref: "https://archive.org/download/geobolivia_c_magistratura.ddrr_bolivia/c_magistratura:ddrr_bolivia.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21709
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localización geográfica oficinas derechos reales, 2017

Este mapa muestra la ubicación de las oficinas de Derechos Reales a nivel nacional. Elaborado por el Consejo de la Magistratura, con datos actualizados a marzo de 2017.

## Ficha técnica

- **Capa original:** `c_magistratura:ddrr_bolivia`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_c_magistratura.ddrr_bolivia`](https://archive.org/details/geobolivia_c_magistratura.ddrr_bolivia)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_c_magistratura.ddrr_bolivia) (`https://archive.org/details/geobolivia_c_magistratura.ddrr_bolivia`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
