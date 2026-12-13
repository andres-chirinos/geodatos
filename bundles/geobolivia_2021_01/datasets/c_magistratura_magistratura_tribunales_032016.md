---
type: "Dataset"
title: "Localización geográfica de Tribunales Judiciales, 2016"
description: "Muestra la ubicación de Tribunales Judiciales a nivel nacional, se describe el nombre del recinto, la tipología, el departamento, dirección y teléfono . Elaborado por el Consejo de la Magistratura, con datos actualizados a abril de 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_c_magistratura.magistratura_tribunales_032016"
    title: "Ítem archivado en Archive.org (geobolivia_c_magistratura.magistratura_tribunales_032016)"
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
      es: "Localización geográfica de Tribunales Judiciales, 2016"
    alt_label:
      - "c_magistratura:magistratura_tribunales_032016"
      - "geobolivia_c_magistratura.magistratura_tribunales_032016"
  distributions:
    - ref: "https://archive.org/download/geobolivia_c_magistratura.magistratura_tribunales_032016/c_magistratura:magistratura_tribunales_032016.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29627
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localización geográfica de Tribunales Judiciales, 2016

Muestra la ubicación de Tribunales Judiciales a nivel nacional, se describe el nombre del recinto, la tipología, el departamento, dirección y teléfono . Elaborado por el Consejo de la Magistratura, con datos actualizados a abril de 2016.

## Ficha técnica

- **Capa original:** `c_magistratura:magistratura_tribunales_032016`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_c_magistratura.magistratura_tribunales_032016`](https://archive.org/details/geobolivia_c_magistratura.magistratura_tribunales_032016)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_c_magistratura.magistratura_tribunales_032016) (`https://archive.org/details/geobolivia_c_magistratura.magistratura_tribunales_032016`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
