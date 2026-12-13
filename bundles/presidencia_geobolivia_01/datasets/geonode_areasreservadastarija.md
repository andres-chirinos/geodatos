---
type: "Dataset"
title: "Mapa de Areas reservadas en el departamento de Tarija_ 2012"
description: "Este mapa muestra la distribución espacial de las áreas reservadas para la exploración petrolífera en el departamento de Tarija. Elaborada por el Ministerio de Hidrocarburos y Energía por medio del proyecto \"Evaluación Ambiental Estratégica en Bolivia\" que realizó la recopilación de información geo…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasreservadastarija"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areasreservadastarija)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasreservadastarija/metadata.json"
    title: "Metadatos de geonode:areasreservadastarija en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasreservadastarija/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Areas reservadas en el departamento de Tarija_ 2012"
    alt_label:
      - "geonode:areasreservadastarija"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areasreservadastarija"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasreservadastarija/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6404
      sha256: "7d84fab7503bcec09fcd05c3e55cdea51933cd00892bef4d69918cb8c84d1d0e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasreservadastarija/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7197
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasreservadastarija/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26189
      sha256: "803a485ae2a3d698d4980ab6a0549318e466f0014421a84f6dda5764c33d823c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasreservadastarija/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasreservadastarija/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasreservadastarija/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.847607, -21.995361, -63.336708, -20.776213]
---

# Mapa de Areas reservadas en el departamento de Tarija_ 2012

Este mapa muestra la distribución espacial de las áreas reservadas para la exploración petrolífera en el departamento de Tarija. Elaborada por el Ministerio de Hidrocarburos y Energía por medio del proyecto "Evaluación Ambiental Estratégica en Bolivia" que realizó la recopilación de información geográfica de fuentes primarias (SERNAP, INRA, ABT, etc) y otras fuentes secundarias, en el año 2012 a escala 1:500000

## Ficha técnica

- **Capa original:** `geonode:areasreservadastarija`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areasreservadastarija`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasreservadastarija)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-63.847607, -21.995361, -63.336708, -20.776213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasreservadastarija/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areasreservadastarija) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasreservadastarija`).
[^metadata]: Metadatos de geonode:areasreservadastarija en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasreservadastarija/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasreservadastarija/datapackage.json`).
