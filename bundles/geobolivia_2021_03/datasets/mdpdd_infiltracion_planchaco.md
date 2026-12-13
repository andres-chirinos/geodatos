---
type: "Dataset"
title: "Mapa de Perdidas por Infiltración de la Region del Chaco"
description: "Información geográfica de infiltracion hídrica de la mancomunidad de municipios de la región del chaco boliviano"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdpdd.infiltracion_planchaco"
    title: "Ítem archivado en Archive.org (geobolivia_mdpdd.infiltracion_planchaco)"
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
      es: "Mapa de Perdidas por Infiltración de la Region del Chaco"
    alt_label:
      - "mdpdd:infiltracion_planchaco"
      - "geobolivia_mdpdd.infiltracion_planchaco"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdpdd.infiltracion_planchaco/mdpdd:infiltracion_planchaco.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1459478
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Perdidas por Infiltración de la Region del Chaco

Información geográfica de infiltracion hídrica de la mancomunidad de municipios de la región del chaco boliviano

## Ficha técnica

- **Capa original:** `mdpdd:infiltracion_planchaco`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdpdd.infiltracion_planchaco`](https://archive.org/details/geobolivia_mdpdd.infiltracion_planchaco)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdpdd.infiltracion_planchaco) (`https://archive.org/details/geobolivia_mdpdd.infiltracion_planchaco`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
