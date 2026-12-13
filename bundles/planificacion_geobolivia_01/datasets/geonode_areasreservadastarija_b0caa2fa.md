---
type: "Dataset"
title: "Áreas reservadas en el departamento de Tarija (2012)"
description: "Información geoespacial de las áreas reservadas para la exploración petrolífera en el departamento de Tarija. Elaborada por el Ministerio de Hidrocarburos y Energía por medio del proyecto \"Evaluación Ambiental Estratégica en Bolivia\" que realizó la recopilación de información geográfica de fuentes…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areasreservadastarija_b0caa2fa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areasreservadastarija_b0caa2fa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasreservadastarija_b0caa2fa/metadata.json"
    title: "Metadatos de geonode:areasreservadastarija_b0caa2fa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasreservadastarija_b0caa2fa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas reservadas en el departamento de Tarija (2012)"
    alt_label:
      - "geonode:areasreservadastarija_b0caa2fa"
      - "geodatosbolivia_planificacion_geobolivia_geonode_areasreservadastarija_b0caa2fa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areasreservadastarija_b0caa2fa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6392
      sha256: "47d60388c93f012268d9116e8d2181f6c54066d3a57117966a2ca4d209934de1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areasreservadastarija_b0caa2fa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7301
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areasreservadastarija_b0caa2fa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26189
      sha256: "803a485ae2a3d698d4980ab6a0549318e466f0014421a84f6dda5764c33d823c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasreservadastarija_b0caa2fa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasreservadastarija_b0caa2fa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasreservadastarija_b0caa2fa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.847607, -21.995361, -63.336708, -20.776213]
---

# Áreas reservadas en el departamento de Tarija (2012)

Información geoespacial de las áreas reservadas para la exploración petrolífera en el departamento de Tarija. Elaborada por el Ministerio de Hidrocarburos y Energía por medio del proyecto "Evaluación Ambiental Estratégica en Bolivia" que realizó la recopilación de información geográfica de fuentes primarias (SERNAP, INRA, ABT, etc) y otras fuentes secundarias, en el año 2012 a escala 1:500000

## Ficha técnica

- **Capa original:** `geonode:areasreservadastarija_b0caa2fa`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_areasreservadastarija_b0caa2fa`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areasreservadastarija_b0caa2fa)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-63.847607, -21.995361, -63.336708, -20.776213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasreservadastarija_b0caa2fa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areasreservadastarija_b0caa2fa) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areasreservadastarija_b0caa2fa`).
[^metadata]: Metadatos de geonode:areasreservadastarija_b0caa2fa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasreservadastarija_b0caa2fa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasreservadastarija_b0caa2fa/datapackage.json`).
