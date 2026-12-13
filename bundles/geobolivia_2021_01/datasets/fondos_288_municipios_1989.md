---
type: "Dataset"
title: "288 municipios (1989)"
description: "Limites administrativos de 288 municipios, actualizado a 1989"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/fondos.288_municipios_1989"
    title: "Ítem archivado en Archive.org (fondos.288_municipios_1989)"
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
      es: "288 municipios (1989)"
    alt_label:
      - "fondos:288_municipios_1989"
      - "fondos.288_municipios_1989"
  distributions:
    - ref: "https://archive.org/download/fondos.288_municipios_1989/fondos:288_municipios_1989.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21719101
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# 288 municipios (1989)

Limites administrativos de 288 municipios, actualizado a 1989

## Ficha técnica

- **Capa original:** `fondos:288_municipios_1989`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`fondos.288_municipios_1989`](https://archive.org/details/fondos.288_municipios_1989)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (fondos.288_municipios_1989) (`https://archive.org/details/fondos.288_municipios_1989`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
