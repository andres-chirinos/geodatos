---
type: "Dataset"
title: "Mapa de rios menores de Bolivia - IGM escala 1:250000"
description: "Este mapa presenta la distribución y características hidrológicas de los ríos de menor orden del territorio nacional. Elaborado y digitalizado en el año 2003, en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia, en base a mapas de presición de la carta nacional a escala 2500…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios/metadata.json"
    title: "Metadatos de geonode:rios en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de rios menores de Bolivia - IGM escala 1:250000"
    alt_label:
      - "geonode:rios"
      - "geodatosbolivia_presidencia_geobolivia_geonode_rios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 145602805
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 405696667
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  coverage:
    spatial_bbox: [-69.625915, -22.89704, -57.480919, -9.68082]
---

# Mapa de rios menores de Bolivia - IGM escala 1:250000

Este mapa presenta la distribución y características hidrológicas de los ríos de menor orden del territorio nacional. Elaborado y digitalizado en el  año 2003, en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia,  en base a mapas de presición de la carta nacional a escala 250000.

## Ficha técnica

- **Capa original:** `geonode:rios`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_rios`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:900913`
- **Número de entidades:** 70851
- **Extensión WGS84:** `[-69.625915, -22.89704, -57.480919, -9.68082]`

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rios) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios`).
[^metadata]: Metadatos de geonode:rios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios/metadata.json`).
