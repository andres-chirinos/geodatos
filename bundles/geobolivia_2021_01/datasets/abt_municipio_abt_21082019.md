---
type: "Dataset"
title: "Incendios Activos en Municipios Críticos Departamento de Santa Cruz, Bolivia 2019"
description: "Muestra los 9 municipios críticos por incendios activos registrados el 21 de agosto del 2019 en el departamento de Santa Cruz, por la Autoridad de Fiscalización y Control de Bosques y Tierra (ABT), estos municipios son: Charagua, San Ignacio, San Matías, Puerto Suárez, San Rafael, San José, Concepc…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/abt.Municipio_ABT_21082019"
    title: "Ítem archivado en Archive.org (abt.Municipio_ABT_21082019)"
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
      es: "Incendios Activos en Municipios Críticos Departamento de Santa Cruz, Bolivia 2019"
    alt_label:
      - "abt:Municipio_ABT_21082019"
      - "abt.Municipio_ABT_21082019"
  distributions:
    - ref: "https://archive.org/download/abt.Municipio_ABT_21082019/abt:Municipio_ABT_21082019.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 968158
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Incendios Activos en Municipios Críticos Departamento de Santa Cruz, Bolivia 2019

Muestra los 9 municipios críticos por incendios activos registrados el 21 de agosto del 2019 en el departamento de Santa Cruz, por la Autoridad de Fiscalización y Control de Bosques y Tierra (ABT), estos municipios son: Charagua, San Ignacio, San Matías, Puerto Suárez, San Rafael, San José, Concepción, El Carmen Rivero Tórrez y Roboré, con un total de 23 incendios. Información obtenida de la ABT a fecha 22 de agosto.

## Ficha técnica

- **Capa original:** `abt:Municipio_ABT_21082019`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`abt.Municipio_ABT_21082019`](https://archive.org/details/abt.Municipio_ABT_21082019)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (abt.Municipio_ABT_21082019) (`https://archive.org/details/abt.Municipio_ABT_21082019`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
