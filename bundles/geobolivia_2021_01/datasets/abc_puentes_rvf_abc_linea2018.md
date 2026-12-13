---
type: "Dataset"
title: "Puentes de la Red Vial Fundamental de Bolivia (líneas), 2018"
description: "Localización de los puentes que forman parte de la red vial fundamental del país, aproximadamente son 686 puentes, la longitud y ancho esta en metros, el código de ruta corresponde a la ruta donde se encuentra el puente. Información administrada por la Administradora Boliviana de Carreteras (ABC) y…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_abc.Puentes_RVF_ABC_linea2018"
    title: "Ítem archivado en Archive.org (geobolivia_abc.Puentes_RVF_ABC_linea2018)"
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
      es: "Puentes de la Red Vial Fundamental de Bolivia (líneas), 2018"
    alt_label:
      - "abc:Puentes_RVF_ABC_linea2018"
      - "geobolivia_abc.Puentes_RVF_ABC_linea2018"
  distributions:
    - ref: "https://archive.org/download/geobolivia_abc.Puentes_RVF_ABC_linea2018/abc:Puentes_RVF_ABC_linea2018.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 260981
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Puentes de la Red Vial Fundamental de Bolivia (líneas), 2018

Localización de los puentes que forman parte de la red vial fundamental del país, aproximadamente son 686 puentes, la longitud y ancho esta en metros, el código de ruta corresponde a la ruta donde se encuentra el puente. Información administrada por la Administradora Boliviana de Carreteras (ABC) y  elaborada por la Gerencia Nacional Tecnica, actualizado hasta diciembre del 2017.

## Ficha técnica

- **Capa original:** `abc:Puentes_RVF_ABC_linea2018`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_abc.Puentes_RVF_ABC_linea2018`](https://archive.org/details/geobolivia_abc.Puentes_RVF_ABC_linea2018)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_abc.Puentes_RVF_ABC_linea2018) (`https://archive.org/details/geobolivia_abc.Puentes_RVF_ABC_linea2018`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
