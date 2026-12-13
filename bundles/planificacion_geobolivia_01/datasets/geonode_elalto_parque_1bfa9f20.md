---
type: "Dataset"
title: "Parques del Municipio El Alto (2015)"
description: "La información geográfica muestra la ubicación y caracteristicas de los Parques del Municipio de El Alto, con sistema de referencia WGS84, proyeccion UTM Zona 19Sur a escala 1:1000. Obtenida a traves de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto g…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_parque_1bfa9f20"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_parque_1bfa9f20)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_parque_1bfa9f20/metadata.json"
    title: "Metadatos de geonode:elalto_parque_1bfa9f20 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_parque_1bfa9f20/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Parques del Municipio El Alto (2015)"
    alt_label:
      - "geonode:elalto_parque_1bfa9f20"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_parque_1bfa9f20"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_parque_1bfa9f20/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 40353
      sha256: "a4e141eb743cf583f05fedf3534c287ec80ad5dcfec94da191d3f5779bdf1f26"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_parque_1bfa9f20/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 155217
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_parque_1bfa9f20/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41028
      sha256: "271e8b69c3b74ca4b454a44cfded8f2c428ef08077c0a7ad98bc1e0bb5f2463c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_parque_1bfa9f20/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_parque_1bfa9f20/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_parque_1bfa9f20/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.262831, -16.569533, -68.148085, -16.460091]
---

# Parques del Municipio El Alto (2015)

La información geográfica muestra la ubicación y caracteristicas de los Parques del Municipio de El Alto, con sistema de referencia WGS84, proyeccion UTM Zona 19Sur a escala 1:1000. Obtenida a traves de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_parque_1bfa9f20`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_parque_1bfa9f20`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_parque_1bfa9f20)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 241
- **Extensión WGS84:** `[-68.262831, -16.569533, -68.148085, -16.460091]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_parque_1bfa9f20/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_parque_1bfa9f20) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_parque_1bfa9f20`).
[^metadata]: Metadatos de geonode:elalto_parque_1bfa9f20 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_parque_1bfa9f20/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_parque_1bfa9f20/datapackage.json`).
