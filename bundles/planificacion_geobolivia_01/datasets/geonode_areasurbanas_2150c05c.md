---
type: "Dataset"
title: "Proyectos de delimitación del área urbana de Chimore, Totora y Porongo, Bolivia (2012)"
description: "La presente información muestra la ubicación geográfica de los expedientes de Homologación de Ordenanzas Municipales de delimitación de áreas urbanas remitidos al Ministerio de Planificación del Desarrollo. Refiriéndose a los procesos administrativos técnico-jurídicos, que permiten aprobar la delim…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areasurbanas_2150c05c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areasurbanas_2150c05c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasurbanas_2150c05c/metadata.json"
    title: "Metadatos de geonode:areasurbanas_2150c05c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasurbanas_2150c05c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos de delimitación del área urbana de Chimore, Totora y Porongo, Bolivia (2012)"
    alt_label:
      - "geonode:areasurbanas_2150c05c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_areasurbanas_2150c05c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areasurbanas_2150c05c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4793
      sha256: "fb082cd717938f316685bb5da89af3e2f3c179e446bd7b5abd61c9bff1d6f23c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areasurbanas_2150c05c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3371
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areasurbanas_2150c05c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18392
      sha256: "6426a899382b9ccaeba80990a8df2507cfe06029e4b85580719e358cb7463fb7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasurbanas_2150c05c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasurbanas_2150c05c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasurbanas_2150c05c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.044066, -17.888939, -63.279035, -15.125707]
---

# Proyectos de delimitación del área urbana de Chimore, Totora y Porongo, Bolivia (2012)

La presente información muestra la ubicación geográfica de los expedientes de Homologación de Ordenanzas Municipales de delimitación de áreas urbanas remitidos al Ministerio de Planificación del Desarrollo. Refiriéndose a los procesos administrativos técnico-jurídicos, que permiten aprobar la delimitación de las Áreas Urbanas de los centros poblados en los Municipios. Remitida por la Unidad de Políticas de Desarrollo Urbano y Catastro dependiente del Viceministerio de Vivienda y Urbanismo a escala 1:1000 en el año 2012.

## Ficha técnica

- **Capa original:** `geonode:areasurbanas_2150c05c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_areasurbanas_2150c05c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areasurbanas_2150c05c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-67.044066, -17.888939, -63.279035, -15.125707]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasurbanas_2150c05c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areasurbanas_2150c05c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areasurbanas_2150c05c`).
[^metadata]: Metadatos de geonode:areasurbanas_2150c05c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasurbanas_2150c05c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasurbanas_2150c05c/datapackage.json`).
