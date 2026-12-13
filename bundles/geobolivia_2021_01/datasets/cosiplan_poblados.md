---
type: "Dataset"
title: "Mapa de Centros Poblados Suramerica, 2015"
description: "Se localizan los puntos que representan áreas donde viven las personas, como por ejemplo villas, pueblos,localidades, parajes, etc."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_cosiplan.poblados"
    title: "Ítem archivado en Archive.org (geobolivia_cosiplan.poblados)"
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
      es: "Mapa de Centros Poblados Suramerica, 2015"
    alt_label:
      - "cosiplan:poblados"
      - "geobolivia_cosiplan.poblados"
  distributions:
    - ref: "https://archive.org/download/geobolivia_cosiplan.poblados/cosiplan:poblados.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48331403
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Centros Poblados Suramerica, 2015

Se localizan los puntos que representan áreas donde viven las personas, como por ejemplo villas, pueblos,localidades, parajes, etc.

## Ficha técnica

- **Capa original:** `cosiplan:poblados`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_cosiplan.poblados`](https://archive.org/details/geobolivia_cosiplan.poblados)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_cosiplan.poblados) (`https://archive.org/details/geobolivia_cosiplan.poblados`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
