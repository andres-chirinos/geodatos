---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Centro de Salud, Bolivia"
description: "Información geoespacial de la localización de los 146 centros de salud que se hallan en la Cuenca del Río Rocha del Departamento de Cochabamba, los tipos son: Centro de Salud (88), Centro con Camas (18), Puesto de Salud (24), Hospital de 2do. nivel (11), Hospital de 3er. nivel (3), Instituto Especi…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_centrosalud_2c717390"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crocha_centrosalud_2c717390)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_centrosalud_2c717390/metadata.json"
    title: "Metadatos de geonode:crocha_centrosalud_2c717390 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_centrosalud_2c717390/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Centro de Salud, Bolivia"
    alt_label:
      - "geonode:crocha_centrosalud_2c717390"
      - "geodatosbolivia_planificacion_geobolivia_geonode_crocha_centrosalud_2c717390"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_centrosalud_2c717390/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11538
      sha256: "12ee0190c9a57a374ba27fdcb461bbf3b76fe570c5e8960e410a0bcb9b3122d0"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_centrosalud_2c717390/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 46563
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_centrosalud_2c717390/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28265
      sha256: "2e024f2ae3a09e6f484dcbcdd5f38c31748d104f269333e8959e8cd6a7ba6cc4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_centrosalud_2c717390/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_centrosalud_2c717390/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_centrosalud_2c717390/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.467227, -17.808, -65.626634, -17.297]
---

# Plan Director Cuenca Río Rocha - Centro de Salud, Bolivia

Información geoespacial de la localización de los 146 centros de salud que se hallan en la Cuenca del Río Rocha del Departamento de Cochabamba, los tipos son: Centro de Salud (88), Centro con Camas (18), Puesto de Salud (24), Hospital de 2do. nivel (11), Hospital de 3er. nivel (3), Instituto Especializado (2). Dato del Viceministerio de Recursos Hídricos y Riego, ha mayo del 2016, a escala 1:250.000.

## Ficha técnica

- **Capa original:** `geonode:crocha_centrosalud_2c717390`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_crocha_centrosalud_2c717390`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_centrosalud_2c717390)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 146
- **Extensión WGS84:** `[-66.467227, -17.808, -65.626634, -17.297]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_centrosalud_2c717390/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crocha_centrosalud_2c717390) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_centrosalud_2c717390`).
[^metadata]: Metadatos de geonode:crocha_centrosalud_2c717390 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_centrosalud_2c717390/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_centrosalud_2c717390/datapackage.json`).
