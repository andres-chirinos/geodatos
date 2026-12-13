---
type: "Dataset"
title: "Componentes - cosude"
description: "Municipios beneficiados por el Programa de reduccion del riesgo de desastres (PRRD)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/cosude.cosude"
    title: "Ítem archivado en Archive.org (cosude.cosude)"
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
      es: "Componentes - cosude"
    alt_label:
      - "cosude:cosude"
      - "cosude.cosude"
  distributions:
    - ref: "https://archive.org/download/cosude.cosude/cosude:cosude.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25169358
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Componentes - cosude

Municipios beneficiados por el Programa de reduccion del riesgo de desastres (PRRD)

## Ficha técnica

- **Capa original:** `cosude:cosude`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`cosude.cosude`](https://archive.org/details/cosude.cosude)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (cosude.cosude) (`https://archive.org/details/cosude.cosude`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
