---
type: "Dataset"
title: "Red Vial Fundamental (RVF) de Bolivia, 2017"
description: "Muestra la Red Vial Fundamental en el país, la longitud se encuentra en kilómetros, los tipos son: Acceso, Carretera, Doble Vía, Retornos y Rotonda. La rodadura la componen: En definición, Pavimentada, Pavimento en construcción y Ripio. Información proporcionada por la Gerencia Nacional Técnica de…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_abc.Red_Vial_Fundamental_ABC_2017"
    title: "Ítem archivado en Archive.org (geobolivia_abc.Red_Vial_Fundamental_ABC_2017)"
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
      es: "Red Vial Fundamental (RVF) de Bolivia, 2017"
    alt_label:
      - "abc:Red_Vial_Fundamental_ABC_2017"
      - "geobolivia_abc.Red_Vial_Fundamental_ABC_2017"
  distributions:
    - ref: "https://archive.org/download/geobolivia_abc.Red_Vial_Fundamental_ABC_2017/abc:Red_Vial_Fundamental_ABC_2017.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29125249
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Red Vial Fundamental (RVF) de Bolivia, 2017

Muestra la Red Vial Fundamental en el país, la longitud se encuentra en kilómetros, los tipos son: Acceso, Carretera, Doble Vía, Retornos y Rotonda. La rodadura la componen: En definición, Pavimentada, Pavimento en construcción y Ripio. Información proporcionada por la Gerencia Nacional Técnica de la Administradora Boliviana de Carreteras (ABC), actualizado hasta el año 2017.

## Ficha técnica

- **Capa original:** `abc:Red_Vial_Fundamental_ABC_2017`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_abc.Red_Vial_Fundamental_ABC_2017`](https://archive.org/details/geobolivia_abc.Red_Vial_Fundamental_ABC_2017)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_abc.Red_Vial_Fundamental_ABC_2017) (`https://archive.org/details/geobolivia_abc.Red_Vial_Fundamental_ABC_2017`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
