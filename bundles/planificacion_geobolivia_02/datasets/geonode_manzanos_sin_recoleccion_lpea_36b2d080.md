---
type: "Dataset"
title: "Manzanos sin recoleccion de basura en las ciudades de La Paz y El Alto (2011)"
description: "Ubicación geográfica e informacion de los manzanos que no cuentan con el servicio de recoleccion de basura en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_manzanos_sin_recoleccion_lpea_36b2d080"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_manzanos_sin_recoleccion_lpea_36b2d080)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanos_sin_recoleccion_lpea_36b2d080/metadata.json"
    title: "Metadatos de geonode:manzanos_sin_recoleccion_lpea_36b2d080 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanos_sin_recoleccion_lpea_36b2d080/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Manzanos sin recoleccion de basura en las ciudades de La Paz y El Alto (2011)"
    alt_label:
      - "geonode:manzanos_sin_recoleccion_lpea_36b2d080"
      - "geodatosbolivia_planificacion_geobolivia_geonode_manzanos_sin_recoleccion_lpea_36b2d080"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_manzanos_sin_recoleccion_lpea_36b2d080/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3741844
      sha256: "7d1b9b4c2be0adc96170fad6cfff3e99497656849cef02d06306607b0dce5b7f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_manzanos_sin_recoleccion_lpea_36b2d080/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12203058
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_manzanos_sin_recoleccion_lpea_36b2d080/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1387820
      sha256: "6a62446753371ecab7d8e92dda5f2eb131ca838fd4d19b7c34337c0744e70058"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanos_sin_recoleccion_lpea_36b2d080/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanos_sin_recoleccion_lpea_36b2d080/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanos_sin_recoleccion_lpea_36b2d080/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.289834, -16.633923, -68.028621, -16.434894]
---

# Manzanos sin recoleccion de basura en las ciudades de La Paz y El Alto (2011)

Ubicación geográfica e informacion de los manzanos que no cuentan con el servicio de recoleccion de basura en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2011. proporcionar información para mejorar el servicio referente a la recolección de basura en las ciudades de La Paz y El Alto,

## Ficha técnica

- **Capa original:** `geonode:manzanos_sin_recoleccion_lpea_36b2d080`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_manzanos_sin_recoleccion_lpea_36b2d080`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_manzanos_sin_recoleccion_lpea_36b2d080)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12262
- **Extensión WGS84:** `[-68.289834, -16.633923, -68.028621, -16.434894]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanos_sin_recoleccion_lpea_36b2d080/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_manzanos_sin_recoleccion_lpea_36b2d080) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_manzanos_sin_recoleccion_lpea_36b2d080`).
[^metadata]: Metadatos de geonode:manzanos_sin_recoleccion_lpea_36b2d080 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanos_sin_recoleccion_lpea_36b2d080/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_manzanos_sin_recoleccion_lpea_36b2d080/datapackage.json`).
