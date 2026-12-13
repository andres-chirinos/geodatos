---
type: "Dataset"
title: "Áreas Protegidas Departamento del Beni, Bolivia 2020"
description: "Muestra las áreas protegidas que se encuentran en el departamento del Beni, tanto Nacional, departamental, municipal y privada, en base al PLUS, información obtenida del Viceministerio de Tierra a octubre del 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mddryt.Areas_Protegidas_Beni"
    title: "Ítem archivado en Archive.org (geobolivia_mddryt.Areas_Protegidas_Beni)"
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
      es: "Áreas Protegidas Departamento del Beni, Bolivia 2020"
    alt_label:
      - "mddryt:Areas_Protegidas_Beni"
      - "geobolivia_mddryt.Areas_Protegidas_Beni"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mddryt.Areas_Protegidas_Beni/mddryt:Areas_Protegidas_Beni.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 788952
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Áreas Protegidas Departamento del Beni, Bolivia 2020

Muestra las áreas protegidas que se encuentran en el departamento del Beni, tanto Nacional, departamental, municipal y privada, en base al PLUS, información obtenida del Viceministerio de Tierra a octubre del 2020.

## Ficha técnica

- **Capa original:** `mddryt:Areas_Protegidas_Beni`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mddryt.Areas_Protegidas_Beni`](https://archive.org/details/geobolivia_mddryt.Areas_Protegidas_Beni)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mddryt.Areas_Protegidas_Beni) (`https://archive.org/details/geobolivia_mddryt.Areas_Protegidas_Beni`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
