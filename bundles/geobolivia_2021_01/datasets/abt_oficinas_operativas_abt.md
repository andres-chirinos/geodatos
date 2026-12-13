---
type: "Dataset"
title: "Oficinas Operativas de la ABT, Bolivia 2017"
description: "Localización de las oficinas operativas que tiene la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT) en el territorio nacional, como ser: Dirección Departamental, Unidad Operativa de Bosques y Tierra, dato obtenido de la ABT."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_abt.OFICINAS_OPERATIVAS_ABT"
    title: "Ítem archivado en Archive.org (geobolivia_abt.OFICINAS_OPERATIVAS_ABT)"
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
      es: "Oficinas Operativas de la ABT, Bolivia 2017"
    alt_label:
      - "abt:OFICINAS_OPERATIVAS_ABT"
      - "geobolivia_abt.OFICINAS_OPERATIVAS_ABT"
  distributions:
    - ref: "https://archive.org/download/geobolivia_abt.OFICINAS_OPERATIVAS_ABT/abt:OFICINAS_OPERATIVAS_ABT.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15982
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Oficinas Operativas de la ABT, Bolivia 2017

Localización de las oficinas operativas que tiene la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT) en el territorio nacional, como ser: Dirección Departamental, Unidad Operativa de Bosques y Tierra, dato obtenido de la ABT.

## Ficha técnica

- **Capa original:** `abt:OFICINAS_OPERATIVAS_ABT`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_abt.OFICINAS_OPERATIVAS_ABT`](https://archive.org/details/geobolivia_abt.OFICINAS_OPERATIVAS_ABT)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_abt.OFICINAS_OPERATIVAS_ABT) (`https://archive.org/details/geobolivia_abt.OFICINAS_OPERATIVAS_ABT`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
