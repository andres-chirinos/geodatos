---
type: "Dataset"
title: "Mapa de riesgo de Inundacion en Bolivia, 2002"
description: "Este mapa representa el riesgo por inundación, donde se puede observar que se presentan de diferentes maneras, en el altiplano ocasiona anegamiento y saturación del suelo por el incremento del nivel freático, en la Cordillera Oriental se presenta un incremento del nivel de los ríos debido a las pre…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_inundacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_inundacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion/metadata.json"
    title: "Metadatos de geonode:inundacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de riesgo de Inundacion en Bolivia, 2002"
    alt_label:
      - "geonode:inundacion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_inundacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_inundacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2528617
      sha256: "c9f4a8dace99971b8999b67b6e1125db90e6c6ea922f6f1b5067f0d032c14a4f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_inundacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4925500
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_inundacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 410038
      sha256: "91102f8628e5ee2976c5d7978ecfbd28f377c59d9d2e471d5bc6782cadd13e46"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.57051, -22.908497, -57.690062, -10.326249]
---

# Mapa de riesgo de Inundacion en Bolivia, 2002

Este mapa representa el riesgo por inundación, donde se puede observar que se presentan de diferentes maneras, en el altiplano ocasiona anegamiento y saturación del suelo por el incremento del nivel freático, en la Cordillera Oriental se presenta un incremento del nivel de los ríos debido a las precipitaciones y en la llanura Chaco Beniana son grandes extensiones inundadas que se mantienen en distintos periodos de tiempo. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:inundacion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_inundacion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_inundacion)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-69.57051, -22.908497, -57.690062, -10.326249]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_inundacion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_inundacion`).
[^metadata]: Metadatos de geonode:inundacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion/datapackage.json`).
