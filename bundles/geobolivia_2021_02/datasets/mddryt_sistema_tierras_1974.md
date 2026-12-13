---
type: "Dataset"
title: "Mapa de los sistemas de tierras, Bolivia 1974"
description: "Clasificación del sistema de tierras, con descripción geológica y fisiográfica."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mddryt.sistema_tierras_1974"
    title: "Ítem archivado en Archive.org (geobolivia_mddryt.sistema_tierras_1974)"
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
      es: "Mapa de los sistemas de tierras, Bolivia 1974"
    alt_label:
      - "mddryt:sistema_tierras_1974"
      - "geobolivia_mddryt.sistema_tierras_1974"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mddryt.sistema_tierras_1974/mddryt:sistema_tierras_1974.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4845124
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de los sistemas de tierras, Bolivia 1974

Clasificación del sistema de tierras, con descripción geológica y fisiográfica.

## Ficha técnica

- **Capa original:** `mddryt:sistema_tierras_1974`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mddryt.sistema_tierras_1974`](https://archive.org/details/geobolivia_mddryt.sistema_tierras_1974)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mddryt.sistema_tierras_1974) (`https://archive.org/details/geobolivia_mddryt.sistema_tierras_1974`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
