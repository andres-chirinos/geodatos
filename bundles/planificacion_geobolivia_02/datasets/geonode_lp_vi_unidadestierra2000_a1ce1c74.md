---
type: "Dataset"
title: "Zonificación de unidades de tierra de los valles interandinos del departamento de La Paz"
description: "Información geoespacial de las unidades de tierra de los valles interandinos del departamento de La Paz Bolivia. Determinadas en base al análisis geomorfológico del relieve y fisiografía del terreno, que constituyen dos variables de importancia crucial para la evaluación de los recursos de la regió…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_unidadestierra2000_a1ce1c74"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_unidadestierra2000_a1ce1c74)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_unidadestierra2000_a1ce1c74/metadata.json"
    title: "Metadatos de geonode:lp_vi_unidadestierra2000_a1ce1c74 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_unidadestierra2000_a1ce1c74/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonificación de unidades de tierra de los valles interandinos del departamento de La Paz"
    alt_label:
      - "geonode:lp_vi_unidadestierra2000_a1ce1c74"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_unidadestierra2000_a1ce1c74"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_unidadestierra2000_a1ce1c74/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 373322
      sha256: "728794c385ea96c6dee7ca130e23f309b483f437c5ef75269647569424773413"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_unidadestierra2000_a1ce1c74/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1131292
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_unidadestierra2000_a1ce1c74/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 191341
      sha256: "62014617b0c1d487ede861d6fd6db50807935617b6869dc473418b4111bd65de"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_unidadestierra2000_a1ce1c74/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_unidadestierra2000_a1ce1c74/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_unidadestierra2000_a1ce1c74/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.241634, -17.637599, -66.764097, -14.455035]
---

# Zonificación de unidades de tierra de los valles interandinos del departamento de La Paz

Información geoespacial de las unidades de tierra de los valles interandinos del departamento de La Paz Bolivia. Determinadas en base al análisis geomorfológico del relieve y fisiografía del terreno, que constituyen dos variables de importancia crucial para la evaluación de los recursos de la región. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000, a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:lp_vi_unidadestierra2000_a1ce1c74`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_unidadestierra2000_a1ce1c74`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_unidadestierra2000_a1ce1c74)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 145
- **Extensión WGS84:** `[-69.241634, -17.637599, -66.764097, -14.455035]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_unidadestierra2000_a1ce1c74/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_unidadestierra2000_a1ce1c74) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_unidadestierra2000_a1ce1c74`).
[^metadata]: Metadatos de geonode:lp_vi_unidadestierra2000_a1ce1c74 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_unidadestierra2000_a1ce1c74/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_unidadestierra2000_a1ce1c74/datapackage.json`).
