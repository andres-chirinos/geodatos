---
type: "Dataset"
title: "Atractivos turísticos de Bolivia (2012)"
description: "Información geoespacial de los atractivos turísticos: elementos naturales, culturales o productos antropológicos, de gran incidencia en el proceso de decisión del turista. El conjunto de atractivos, incluye a su vez una descripción del destino, localización y una serie de recomendaciones que permit…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_atractivos_turisticos2012_3498b2ba"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_atractivos_turisticos2012_3498b2ba)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_atractivos_turisticos2012_3498b2ba/metadata.json"
    title: "Metadatos de geonode:atractivos_turisticos2012_3498b2ba en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_atractivos_turisticos2012_3498b2ba/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Atractivos turísticos de Bolivia (2012)"
    alt_label:
      - "geonode:atractivos_turisticos2012_3498b2ba"
      - "geodatosbolivia_planificacion_geobolivia_geonode_atractivos_turisticos2012_3498b2ba"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_atractivos_turisticos2012_3498b2ba/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20293
      sha256: "6c21226d0b0e47812451e5f366d82daa73fdd9834555a0b916c8f51e60d8b440"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_atractivos_turisticos2012_3498b2ba/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 78948
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_atractivos_turisticos2012_3498b2ba/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26942
      sha256: "15cc826633399d08f4f3f21a9241771c1f127a7ff9798965370a5816d5713ea9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_atractivos_turisticos2012_3498b2ba/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_atractivos_turisticos2012_3498b2ba/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_atractivos_turisticos2012_3498b2ba/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.173069, -22.828244, -63.181475, -11.017931]
---

# Atractivos turísticos de Bolivia (2012)

Información geoespacial de los atractivos turísticos: elementos naturales, culturales o productos antropológicos, de gran incidencia en el proceso de decisión del turista. El conjunto de atractivos, incluye a su vez una descripción del destino, localización y una serie de recomendaciones que permitan disfrutar al máximo de los atractivos incluidos en el programa de gestión territorial turístico “Destino Bolivia” que viene incentivando el Viceministerio de Turismo en el 2012.

## Ficha técnica

- **Capa original:** `geonode:atractivos_turisticos2012_3498b2ba`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_atractivos_turisticos2012_3498b2ba`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_atractivos_turisticos2012_3498b2ba)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 173
- **Extensión WGS84:** `[-69.173069, -22.828244, -63.181475, -11.017931]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_atractivos_turisticos2012_3498b2ba/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_atractivos_turisticos2012_3498b2ba) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_atractivos_turisticos2012_3498b2ba`).
[^metadata]: Metadatos de geonode:atractivos_turisticos2012_3498b2ba en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_atractivos_turisticos2012_3498b2ba/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_atractivos_turisticos2012_3498b2ba/datapackage.json`).
