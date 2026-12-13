---
type: "Dataset"
title: "Oficinas Regionales INSA"
description: "Localización de Oficina central y regionales de INSA"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_insa.Oficinas_Regionales"
    title: "Ítem archivado en Archive.org (geobolivia_insa.Oficinas_Regionales)"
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
      es: "Oficinas Regionales INSA"
    alt_label:
      - "insa:Oficinas_Regionales"
      - "geobolivia_insa.Oficinas_Regionales"
  distributions:
    - ref: "https://archive.org/download/geobolivia_insa.Oficinas_Regionales/insa:Oficinas_Regionales.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2090
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Oficinas Regionales INSA

Localización de Oficina central y regionales de INSA

## Ficha técnica

- **Capa original:** `insa:Oficinas_Regionales`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_insa.Oficinas_Regionales`](https://archive.org/details/geobolivia_insa.Oficinas_Regionales)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_insa.Oficinas_Regionales) (`https://archive.org/details/geobolivia_insa.Oficinas_Regionales`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
