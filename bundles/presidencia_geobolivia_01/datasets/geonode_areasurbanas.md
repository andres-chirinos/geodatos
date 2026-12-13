---
type: "Dataset"
title: "Proyectos de delimitación del área urbana de Chimore_ Totora y Porongo_ Bolivia 2012"
description: "La presente información muestra la ubicación geográfica de los expedientes de Homologación de Ordenanzas Municipales de delimitación de áreas urbanas remitidos al Ministerio de Planificación del Desarrollo. Refiriéndose a los procesos administrativos técnico-jurídicos, que permiten aprobar la delim…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasurbanas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areasurbanas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasurbanas/metadata.json"
    title: "Metadatos de geonode:areasurbanas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasurbanas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos de delimitación del área urbana de Chimore_ Totora y Porongo_ Bolivia 2012"
    alt_label:
      - "geonode:areasurbanas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areasurbanas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasurbanas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4810
      sha256: "e84de0b422f512b4b5d83f0f44f6d587593d71219d2028625a6dc648204f610f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasurbanas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3319
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasurbanas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18392
      sha256: "6426a899382b9ccaeba80990a8df2507cfe06029e4b85580719e358cb7463fb7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasurbanas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasurbanas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasurbanas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.044066, -17.888939, -63.279035, -15.125707]
---

# Proyectos de delimitación del área urbana de Chimore_ Totora y Porongo_ Bolivia 2012

La presente información muestra la ubicación geográfica de los expedientes de Homologación de Ordenanzas Municipales de delimitación de áreas urbanas remitidos al Ministerio de Planificación del Desarrollo. Refiriéndose a los procesos administrativos técnico-jurídicos, que permiten aprobar la delimitación de las Áreas Urbanas de los centros poblados en los Municipios. Remitida por la Unidad de Políticas de Desarrollo Urbano y Catastro dependiente del Viceministerio de Vivienda y Urbanismo a escala 1:1000 en el año 2012.

## Ficha técnica

- **Capa original:** `geonode:areasurbanas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areasurbanas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasurbanas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-67.044066, -17.888939, -63.279035, -15.125707]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasurbanas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areasurbanas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasurbanas`).
[^metadata]: Metadatos de geonode:areasurbanas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasurbanas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasurbanas/datapackage.json`).
