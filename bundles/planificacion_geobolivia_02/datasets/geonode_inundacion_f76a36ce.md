---
type: "Dataset"
title: "Riesgo de Inundación en Bolivia (2002)"
description: "Información geoespacial del riesgo por inundación, donde se puede observar que se presentan de diferentes maneras, en el altiplano ocasiona anegamiento y saturación del suelo por el incremento del nivel freático, en la Cordillera Oriental se presenta un incremento del nivel de los ríos debido a las…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_inundacion_f76a36ce"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_inundacion_f76a36ce)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inundacion_f76a36ce/metadata.json"
    title: "Metadatos de geonode:inundacion_f76a36ce en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inundacion_f76a36ce/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo de Inundación en Bolivia (2002)"
    alt_label:
      - "geonode:inundacion_f76a36ce"
      - "geodatosbolivia_planificacion_geobolivia_geonode_inundacion_f76a36ce"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_inundacion_f76a36ce/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2232997
      sha256: "3ffd5fa0bcca8dd67c176df403da1de29c7d7695cbca22676cd7d9eb4f901b09"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_inundacion_f76a36ce/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4910188
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_inundacion_f76a36ce/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 408892
      sha256: "ec477cd24bd8b7901329ca19bc369fcdebf4054648bcb8efde00bd1d8f9aa64b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inundacion_f76a36ce/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inundacion_f76a36ce/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inundacion_f76a36ce/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.57051, -22.908497, -57.690062, -10.326249]
---

# Riesgo de Inundación en Bolivia (2002)

Información geoespacial del riesgo por inundación, donde se puede observar que se presentan de diferentes maneras, en el altiplano ocasiona anegamiento y saturación del suelo por el incremento del nivel freático, en la Cordillera Oriental se presenta un incremento del nivel de los ríos debido a las precipitaciones y en la llanura Chaco Beniana son grandes extensiones inundadas que se mantienen en distintos periodos de tiempo. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:inundacion_f76a36ce`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_inundacion_f76a36ce`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_inundacion_f76a36ce)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-69.57051, -22.908497, -57.690062, -10.326249]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inundacion_f76a36ce/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_inundacion_f76a36ce) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_inundacion_f76a36ce`).
[^metadata]: Metadatos de geonode:inundacion_f76a36ce en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inundacion_f76a36ce/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_inundacion_f76a36ce/datapackage.json`).
