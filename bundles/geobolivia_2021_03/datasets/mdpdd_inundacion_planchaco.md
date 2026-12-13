---
type: "Dataset"
title: "Mapa de Inundación de la Region del Chaco"
description: "Información geográfica de eventos de inundación de la mancomunidad de municipios de la región del chaco boliviano"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdpdd.inundacion_planchaco"
    title: "Ítem archivado en Archive.org (geobolivia_mdpdd.inundacion_planchaco)"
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
      es: "Mapa de Inundación de la Region del Chaco"
    alt_label:
      - "mdpdd:inundacion_planchaco"
      - "geobolivia_mdpdd.inundacion_planchaco"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdpdd.inundacion_planchaco/mdpdd:inundacion_planchaco.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 716904
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Inundación de la Region del Chaco

Información geográfica de eventos de inundación de la mancomunidad de municipios de la región del chaco boliviano

## Ficha técnica

- **Capa original:** `mdpdd:inundacion_planchaco`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdpdd.inundacion_planchaco`](https://archive.org/details/geobolivia_mdpdd.inundacion_planchaco)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdpdd.inundacion_planchaco) (`https://archive.org/details/geobolivia_mdpdd.inundacion_planchaco`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
