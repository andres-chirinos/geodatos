---
type: "Dataset"
title: "Mapa de aptitud geológica del Municipio de La Paz, 2013"
description: "muestra información espacial sobre las características de aptitud geológica, en donde se identifica las condiciones favorables y desfavorables en cuanto a la susceptibilidad en términos geológicos que tiene el municipio de La Paz. Elaborado por el Gobierno Autónomo Municipal de La Paz, en el año 20…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.aptitud_geologica"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.aptitud_geologica)"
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
      es: "Mapa de aptitud geológica del Municipio de La Paz, 2013"
    alt_label:
      - "GobMunicipal:aptitud_geologica"
      - "geobolivia_GobMunicipal.aptitud_geologica"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.aptitud_geologica/GobMunicipal:aptitud_geologica.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4060435
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de aptitud geológica del Municipio de La Paz, 2013

muestra información espacial sobre las características de aptitud geológica, en donde se identifica las condiciones favorables y desfavorables en cuanto a la susceptibilidad en términos geológicos que tiene el municipio de La Paz. Elaborado por el Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `GobMunicipal:aptitud_geologica`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.aptitud_geologica`](https://archive.org/details/geobolivia_GobMunicipal.aptitud_geologica)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.aptitud_geologica) (`https://archive.org/details/geobolivia_GobMunicipal.aptitud_geologica`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
