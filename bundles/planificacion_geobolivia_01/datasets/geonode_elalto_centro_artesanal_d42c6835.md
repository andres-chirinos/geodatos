---
type: "Dataset"
title: "Centros Artesanales del Municipio El Alto (2015)"
description: "La información geográfica muestra la ubicación y características de los Centros Artesanales del Municipio de El Alto, con sistema de referencia WGS84, proyección UTM Zona 19Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_artesanal_d42c6835"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_artesanal_d42c6835)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centro_artesanal_d42c6835/metadata.json"
    title: "Metadatos de geonode:elalto_centro_artesanal_d42c6835 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centro_artesanal_d42c6835/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros Artesanales del Municipio El Alto (2015)"
    alt_label:
      - "geonode:elalto_centro_artesanal_d42c6835"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_artesanal_d42c6835"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_artesanal_d42c6835/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6286
      sha256: "a04172063c25c99b954c380b8aee7d35f77ba973549b44e8ecf6bf4031e2428d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_artesanal_d42c6835/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8294
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_artesanal_d42c6835/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19996
      sha256: "1b996a058604c9f3e38ff342416c821c3bdd04e5876f8f98a076a9d5f2b83836"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centro_artesanal_d42c6835/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centro_artesanal_d42c6835/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centro_artesanal_d42c6835/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.242825, -16.564343, -68.1936, -16.491899]
---

# Centros Artesanales del Municipio El Alto (2015)

La información geográfica muestra la ubicación y características de los Centros Artesanales del Municipio de El Alto, con sistema de referencia WGS84, proyección UTM Zona 19Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_centro_artesanal_d42c6835`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_artesanal_d42c6835`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_artesanal_d42c6835)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-68.242825, -16.564343, -68.1936, -16.491899]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centro_artesanal_d42c6835/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_artesanal_d42c6835) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_centro_artesanal_d42c6835`).
[^metadata]: Metadatos de geonode:elalto_centro_artesanal_d42c6835 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centro_artesanal_d42c6835/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_centro_artesanal_d42c6835/datapackage.json`).
