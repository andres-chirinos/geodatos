---
type: "Dataset"
title: "Indice hojas topográficas 1:250000"
description: "Mosaico de cartas topográficas 1:250.000 del IGM"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/igm.IndiceHojasTopograficas250000"
    title: "Ítem archivado en Archive.org (igm.IndiceHojasTopograficas250000)"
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
      es: "Indice hojas topográficas 1:250000"
    alt_label:
      - "igm:IndiceHojasTopograficas250000"
      - "igm.IndiceHojasTopograficas250000"
  distributions:
    - ref: "https://archive.org/download/igm.IndiceHojasTopograficas250000/igm:IndiceHojasTopograficas250000.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 38861
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Indice hojas topográficas 1:250000

Mosaico de cartas topográficas 1:250.000 del IGM

## Ficha técnica

- **Capa original:** `igm:IndiceHojasTopograficas250000`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`igm.IndiceHojasTopograficas250000`](https://archive.org/details/igm.IndiceHojasTopograficas250000)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (igm.IndiceHojasTopograficas250000) (`https://archive.org/details/igm.IndiceHojasTopograficas250000`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
