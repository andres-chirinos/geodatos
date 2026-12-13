---
type: "Dataset"
title: "Mapa de Vulnerabilidad por Exposición Física del Municipio de Huayllamarca, 2012"
description: "Cartografía de vulnerabilidad en el ámbito agropecuario - PROSUCO"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_prrd.Exposicion_fisica_Huayllamarca"
    title: "Ítem archivado en Archive.org (geobolivia_prrd.Exposicion_fisica_Huayllamarca)"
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
      es: "Mapa de Vulnerabilidad por Exposición Física del Municipio de Huayllamarca, 2012"
    alt_label:
      - "prrd:Exposicion_fisica_Huayllamarca"
      - "geobolivia_prrd.Exposicion_fisica_Huayllamarca"
  distributions:
    - ref: "https://archive.org/download/geobolivia_prrd.Exposicion_fisica_Huayllamarca/prrd:Exposicion_fisica_Huayllamarca.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 899403
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Vulnerabilidad por Exposición Física del Municipio de Huayllamarca, 2012

Cartografía de vulnerabilidad en el ámbito agropecuario - PROSUCO

## Ficha técnica

- **Capa original:** `prrd:Exposicion_fisica_Huayllamarca`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_prrd.Exposicion_fisica_Huayllamarca`](https://archive.org/details/geobolivia_prrd.Exposicion_fisica_Huayllamarca)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_prrd.Exposicion_fisica_Huayllamarca) (`https://archive.org/details/geobolivia_prrd.Exposicion_fisica_Huayllamarca`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
