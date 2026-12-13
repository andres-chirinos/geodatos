---
type: "Dataset"
title: "Municipios de Intervención PAPS II FONADIN, BOLIVIA 2018"
description: "Muestra los 16 municipios de intervención del \"Programa de Apoyo a la Política Sectorial para implementar la Estrategia Nacional de Desarrollo Integral con Coca\" (PAPS II), información obtenida del Fondo Nacional de Desarrollo Integral (FONADIN)."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_fonadal.municipios_intervencion"
    title: "Ítem archivado en Archive.org (geobolivia_fonadal.municipios_intervencion)"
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
      es: "Municipios de Intervención PAPS II FONADIN, BOLIVIA 2018"
    alt_label:
      - "fonadal:municipios_intervencion"
      - "geobolivia_fonadal.municipios_intervencion"
  distributions:
    - ref: "https://archive.org/download/geobolivia_fonadal.municipios_intervencion/fonadal:municipios_intervencion.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1407118
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Municipios de Intervención PAPS II FONADIN, BOLIVIA 2018

Muestra los 16 municipios de intervención del "Programa de Apoyo a la Política Sectorial para implementar la Estrategia Nacional de Desarrollo Integral con Coca" (PAPS II), información obtenida del Fondo Nacional de Desarrollo Integral (FONADIN).

## Ficha técnica

- **Capa original:** `fonadal:municipios_intervencion`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_fonadal.municipios_intervencion`](https://archive.org/details/geobolivia_fonadal.municipios_intervencion)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_fonadal.municipios_intervencion) (`https://archive.org/details/geobolivia_fonadal.municipios_intervencion`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
