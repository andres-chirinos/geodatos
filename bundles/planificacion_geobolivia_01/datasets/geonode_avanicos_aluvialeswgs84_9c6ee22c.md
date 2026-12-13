---
type: "Dataset"
title: "Avanicos Aluviales en el Municipio de La Paz (2013)"
description: "Informacion geoespacial de los abanicos aluviales, que son depósitos de detritos clásticos, que vistos en planta presentan formas característicamente cónicas. Este tipo de sistemas se desarrollan en las zonas aledañas a las porciones que delimitan los escarpes de altos morfológicos, en donde el apo…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_avanicos_aluvialeswgs84_9c6ee22c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_avanicos_aluvialeswgs84_9c6ee22c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avanicos_aluvialeswgs84_9c6ee22c/metadata.json"
    title: "Metadatos de geonode:avanicos_aluvialeswgs84_9c6ee22c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avanicos_aluvialeswgs84_9c6ee22c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Avanicos Aluviales en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:avanicos_aluvialeswgs84_9c6ee22c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_avanicos_aluvialeswgs84_9c6ee22c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_avanicos_aluvialeswgs84_9c6ee22c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 97653
      sha256: "44c67cfc2db4e6a2f4959dec6f2a60f8aba85f39250aeb518a405e435a23ba32"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_avanicos_aluvialeswgs84_9c6ee22c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 313834
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_avanicos_aluvialeswgs84_9c6ee22c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48504
      sha256: "8c95a3b8cfa3176f2141a41c53a10a8d8ab4aaf1fae6acd91069c54053c8f6e6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avanicos_aluvialeswgs84_9c6ee22c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avanicos_aluvialeswgs84_9c6ee22c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avanicos_aluvialeswgs84_9c6ee22c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.164224, -16.548753, -68.028077, -16.423334]
---

# Avanicos Aluviales en el Municipio de La Paz (2013)

Informacion geoespacial de los abanicos aluviales, que son depósitos de detritos clásticos, que vistos en planta presentan formas característicamente cónicas. Este tipo de sistemas se desarrollan en las zonas aledañas a las porciones que delimitan los escarpes de altos morfológicos, en donde el aporte de sedimentos es mucho mayor y las corrientes son confinadas a valles angostos que se tienen dentro de una cuenca adyacente, que existen en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:avanicos_aluvialeswgs84_9c6ee22c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_avanicos_aluvialeswgs84_9c6ee22c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_avanicos_aluvialeswgs84_9c6ee22c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 397
- **Extensión WGS84:** `[-68.164224, -16.548753, -68.028077, -16.423334]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avanicos_aluvialeswgs84_9c6ee22c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_avanicos_aluvialeswgs84_9c6ee22c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_avanicos_aluvialeswgs84_9c6ee22c`).
[^metadata]: Metadatos de geonode:avanicos_aluvialeswgs84_9c6ee22c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avanicos_aluvialeswgs84_9c6ee22c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_avanicos_aluvialeswgs84_9c6ee22c/datapackage.json`).
