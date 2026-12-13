---
type: "Dataset"
title: "Mapa de Isotermas del Municipio de La Paz"
description: "Muestra información del la variación de temperaturas representadas por isotermas, el área urbana del Municipio de La Paz presenta climas entre fríos a templados. Por las características naturales y geográficas del Municipio, se puede evidenciar que existen variaciones importantes de temperatura, es…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.isotermaswgs84"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.isotermaswgs84)"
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
      es: "Mapa de Isotermas del Municipio de La Paz"
    alt_label:
      - "GobMunicipal:isotermaswgs84"
      - "geobolivia_GobMunicipal.isotermaswgs84"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.isotermaswgs84/GobMunicipal:isotermaswgs84.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 85772
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Isotermas del Municipio de La Paz

Muestra información del la variación de temperaturas representadas por isotermas, el área urbana del Municipio de La Paz presenta climas entre fríos a templados. Por las características naturales y geográficas del Municipio, se puede evidenciar que existen variaciones importantes de temperatura, es así que el Macrodistrito de Zongo, presenta temperaturas entre los 20ºC hasta los 30ºC y el Macrodistrito de Hampaturi, que presenta temperaturas que oscilan entre los 0ºC hasta los -5ºC. Datro del año 2013 GAMLP.

## Ficha técnica

- **Capa original:** `GobMunicipal:isotermaswgs84`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.isotermaswgs84`](https://archive.org/details/geobolivia_GobMunicipal.isotermaswgs84)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.isotermaswgs84) (`https://archive.org/details/geobolivia_GobMunicipal.isotermaswgs84`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
