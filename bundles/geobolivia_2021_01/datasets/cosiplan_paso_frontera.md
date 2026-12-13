---
type: "Dataset"
title: "Mapa Paso de Frontera Suramerica, 2015"
description: "Puntos que representan la ubicación geográfica de lugares para la entrada y salida de un país oficialmente reconocidos por éste. Puede ser marítimo, fluvial, terrestre y aeroportuario. contiene información acerda de: nombre, tipo de paso, control fronterizo asociado entre otras."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_cosiplan.paso_frontera"
    title: "Ítem archivado en Archive.org (geobolivia_cosiplan.paso_frontera)"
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
      es: "Mapa Paso de Frontera Suramerica, 2015"
    alt_label:
      - "cosiplan:paso_frontera"
      - "geobolivia_cosiplan.paso_frontera"
  distributions:
    - ref: "https://archive.org/download/geobolivia_cosiplan.paso_frontera/cosiplan:paso_frontera.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 317011
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa Paso de Frontera Suramerica, 2015

Puntos que representan la ubicación geográfica de lugares para la entrada y salida de un país oficialmente reconocidos por éste. Puede ser marítimo, fluvial, terrestre y aeroportuario. contiene información acerda de: nombre, tipo de paso, control fronterizo asociado entre otras.

## Ficha técnica

- **Capa original:** `cosiplan:paso_frontera`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_cosiplan.paso_frontera`](https://archive.org/details/geobolivia_cosiplan.paso_frontera)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_cosiplan.paso_frontera) (`https://archive.org/details/geobolivia_cosiplan.paso_frontera`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
