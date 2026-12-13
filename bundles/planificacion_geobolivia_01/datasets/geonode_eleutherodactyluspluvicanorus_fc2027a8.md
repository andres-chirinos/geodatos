---
type: "Dataset"
title: "Eleutherodactyluspluvicanorus"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactyluspluvicanorus_fc2027a8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactyluspluvicanorus_fc2027a8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactyluspluvicanorus_fc2027a8/metadata.json"
    title: "Metadatos de geonode:eleutherodactyluspluvicanorus_fc2027a8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactyluspluvicanorus_fc2027a8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Eleutherodactyluspluvicanorus"
    alt_label:
      - "geonode:eleutherodactyluspluvicanorus_fc2027a8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactyluspluvicanorus_fc2027a8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactyluspluvicanorus_fc2027a8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17067
      sha256: "2b0bcb268c60e41986000c749147598e4a17644b8a58c8b84c1ce465208f18c4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactyluspluvicanorus_fc2027a8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 449366
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactyluspluvicanorus_fc2027a8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38745
      sha256: "fdbb33eb579ff0a673c8d6e5e4fdfc7754fb6906c6cd00624c81baf4c2215f32"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactyluspluvicanorus_fc2027a8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactyluspluvicanorus_fc2027a8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactyluspluvicanorus_fc2027a8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.074994, -18.233331, -63.591661, -16.824998]
---

# Eleutherodactyluspluvicanorus

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:eleutherodactyluspluvicanorus_fc2027a8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactyluspluvicanorus_fc2027a8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactyluspluvicanorus_fc2027a8)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 412
- **Extensión WGS84:** `[-66.074994, -18.233331, -63.591661, -16.824998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactyluspluvicanorus_fc2027a8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactyluspluvicanorus_fc2027a8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactyluspluvicanorus_fc2027a8`).
[^metadata]: Metadatos de geonode:eleutherodactyluspluvicanorus_fc2027a8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactyluspluvicanorus_fc2027a8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactyluspluvicanorus_fc2027a8/datapackage.json`).
