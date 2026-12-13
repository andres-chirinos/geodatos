---
type: "Dataset"
title: "Proyectos Cofinanciados Gestión 2017 FONADIN, Bolivia"
description: "Localización referencial de los proyectos cofinanciados y ejecutados por el FONADIN durante la gestión 2017, corresponde a 88 proyectos que se hallan en el territorio nacional. La ubicación de los proyectos productivos hace referencia a la comunidad mas representativa o con mas beneficiarios. Infor…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_fonadal.proyecto_2017"
    title: "Ítem archivado en Archive.org (geobolivia_fonadal.proyecto_2017)"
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
      es: "Proyectos Cofinanciados Gestión 2017 FONADIN, Bolivia"
    alt_label:
      - "fonadal:proyecto_2017"
      - "geobolivia_fonadal.proyecto_2017"
  distributions:
    - ref: "https://archive.org/download/geobolivia_fonadal.proyecto_2017/fonadal:proyecto_2017.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 53759
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Proyectos Cofinanciados Gestión 2017 FONADIN, Bolivia

Localización referencial de los proyectos cofinanciados y ejecutados por el FONADIN durante la gestión 2017, corresponde a 88 proyectos que se hallan en el territorio nacional. La ubicación de los proyectos productivos hace referencia a la comunidad mas representativa o con mas beneficiarios. Información obtenida del Fondo Nacional de Desarrollo Integral (FONADIN).

## Ficha técnica

- **Capa original:** `fonadal:proyecto_2017`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_fonadal.proyecto_2017`](https://archive.org/details/geobolivia_fonadal.proyecto_2017)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_fonadal.proyecto_2017) (`https://archive.org/details/geobolivia_fonadal.proyecto_2017`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
