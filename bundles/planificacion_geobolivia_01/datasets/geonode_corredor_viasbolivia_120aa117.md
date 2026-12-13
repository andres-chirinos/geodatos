---
type: "Dataset"
title: "Corredores Viales de Integración Bolivia (2016)"
description: "Información geoespacial de los 5 corredores viales más principales que tiene Bolivia que son: Central - Sur, Este - Oeste, Norte - Sur, Oeste - Norte y Oeste - Sur, integrando los 9 departamentos y conectando con los países vecinos: Brasil, Paraguay, Argentina, Chile y Perú. Los corredores permiten…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_corredor_viasbolivia_120aa117"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_corredor_viasbolivia_120aa117)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_corredor_viasbolivia_120aa117/metadata.json"
    title: "Metadatos de geonode:corredor_viasbolivia_120aa117 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_corredor_viasbolivia_120aa117/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Corredores Viales de Integración Bolivia (2016)"
    alt_label:
      - "geonode:corredor_viasbolivia_120aa117"
      - "geodatosbolivia_planificacion_geobolivia_geonode_corredor_viasbolivia_120aa117"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_corredor_viasbolivia_120aa117/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2497488
      sha256: "f66337b25e5f94e8fe04e75605443bd81c7c6b28ff2a41a27e1cb058e81ecc3c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_corredor_viasbolivia_120aa117/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5366089
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_corredor_viasbolivia_120aa117/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 150012
      sha256: "5fb5fcdd6fce9c9439412ce9590c78a2792ee45953d4397b59514e92e25e5db9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_corredor_viasbolivia_120aa117/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_corredor_viasbolivia_120aa117/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_corredor_viasbolivia_120aa117/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.254442, -22.735425, -57.707988, -10.808227]
---

# Corredores Viales de Integración Bolivia (2016)

Información geoespacial de los 5 corredores viales más principales que tiene Bolivia que son: Central - Sur, Este - Oeste, Norte - Sur, Oeste - Norte y Oeste - Sur, integrando los 9 departamentos y conectando con los países vecinos: Brasil, Paraguay, Argentina, Chile y Perú. Los corredores permiten el crecimiento económico del país y se hallan conformando la red vial Fundamental que tiene una extensión de 16.054,35. Información obtenida de Vías Bolivia dato actualizado a diciembre 2016.

## Ficha técnica

- **Capa original:** `geonode:corredor_viasbolivia_120aa117`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_corredor_viasbolivia_120aa117`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_corredor_viasbolivia_120aa117)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 222
- **Extensión WGS84:** `[-69.254442, -22.735425, -57.707988, -10.808227]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_corredor_viasbolivia_120aa117/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_corredor_viasbolivia_120aa117) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_corredor_viasbolivia_120aa117`).
[^metadata]: Metadatos de geonode:corredor_viasbolivia_120aa117 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_corredor_viasbolivia_120aa117/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_corredor_viasbolivia_120aa117/datapackage.json`).
