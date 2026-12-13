---
type: "Dataset"
title: "273 municipios (1985)"
description: "Limites administrativos de 273 municipios, actualizado a 1985"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/fondos.273_municipios_1985"
    title: "Ítem archivado en Archive.org (fondos.273_municipios_1985)"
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
      es: "273 municipios (1985)"
    alt_label:
      - "fondos:273_municipios_1985"
      - "fondos.273_municipios_1985"
  distributions:
    - ref: "https://archive.org/download/fondos.273_municipios_1985/fondos:273_municipios_1985.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21164870
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# 273 municipios (1985)

Limites administrativos de 273 municipios, actualizado a 1985

## Ficha técnica

- **Capa original:** `fondos:273_municipios_1985`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`fondos.273_municipios_1985`](https://archive.org/details/fondos.273_municipios_1985)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (fondos.273_municipios_1985) (`https://archive.org/details/fondos.273_municipios_1985`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
