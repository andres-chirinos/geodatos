---
type: "Dataset"
title: "Mapa de Vulnerabilidad por Disponibilidad de Agua - Municipio Achacachi"
description: "Cartografia de vulnerabilidad climatica en el ambito agropecuario - PROSUCO"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_prrd.Vuln_disponibilidad_aguawgs84"
    title: "Ítem archivado en Archive.org (geobolivia_prrd.Vuln_disponibilidad_aguawgs84)"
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
      es: "Mapa de Vulnerabilidad por Disponibilidad de Agua - Municipio Achacachi"
    alt_label:
      - "prrd:Vuln_disponibilidad_aguawgs84"
      - "geobolivia_prrd.Vuln_disponibilidad_aguawgs84"
  distributions:
    - ref: "https://archive.org/download/geobolivia_prrd.Vuln_disponibilidad_aguawgs84/prrd:Vuln_disponibilidad_aguawgs84.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 504303
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Vulnerabilidad por Disponibilidad de Agua - Municipio Achacachi

Cartografia de vulnerabilidad climatica en el ambito agropecuario - PROSUCO

## Ficha técnica

- **Capa original:** `prrd:Vuln_disponibilidad_aguawgs84`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_prrd.Vuln_disponibilidad_aguawgs84`](https://archive.org/details/geobolivia_prrd.Vuln_disponibilidad_aguawgs84)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_prrd.Vuln_disponibilidad_aguawgs84) (`https://archive.org/details/geobolivia_prrd.Vuln_disponibilidad_aguawgs84`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
