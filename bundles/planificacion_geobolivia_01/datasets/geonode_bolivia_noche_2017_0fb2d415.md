---
type: "Dataset"
title: "Luces Nocturnas Bolivia (2017)"
description: "Información geoespacial que muestra las luces nocturnas en el territorio nacional el año 2017, datos elaborados a partir de imágenes compuestas de radiancia promedio mensual que utilizan datos nocturnos de la Banda de día / noche (DNB) de Radiometer Vising Infrared Imaging Suite (VIIRS). Producto g…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2017_0fb2d415"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2017_0fb2d415)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2017_0fb2d415/metadata.json"
    title: "Metadatos de geonode:bolivia_noche_2017_0fb2d415 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2017_0fb2d415/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Luces Nocturnas Bolivia (2017)"
    alt_label:
      - "geonode:bolivia_noche_2017_0fb2d415"
      - "geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2017_0fb2d415"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2017_0fb2d415/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 173232
      sha256: "872375ef258ac309937d06bd34fa0d93d37f1db271614e10ff8f2926cc0f4a29"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2017_0fb2d415/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 670770
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2017_0fb2d415/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 98088
      sha256: "6a177ce9e6bb9d30bbd93326c6562b578842613790137b78937f5f7080e9d67a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2017_0fb2d415/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2017_0fb2d415/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2017_0fb2d415/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574807, -22.751617, -57.598453, -9.703248]
---

# Luces Nocturnas Bolivia (2017)

Información geoespacial que muestra las luces nocturnas en el territorio nacional el año 2017, datos elaborados a partir de imágenes compuestas de radiancia promedio mensual que utilizan datos nocturnos de la Banda de día / noche (DNB) de Radiometer Vising Infrared Imaging Suite (VIIRS). Producto generado por el Grupo de Observación de la Tierra, Centro Nacional de Datos Geofísicos de NOAA. Disponibles en Google Earth Engine. Información obtenida del Viceministerio de Electricidad y Energías Alternativas a octubre 2019.

## Ficha técnica

- **Capa original:** `geonode:bolivia_noche_2017_0fb2d415`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2017_0fb2d415`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2017_0fb2d415)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1806
- **Extensión WGS84:** `[-69.574807, -22.751617, -57.598453, -9.703248]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2017_0fb2d415/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2017_0fb2d415) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2017_0fb2d415`).
[^metadata]: Metadatos de geonode:bolivia_noche_2017_0fb2d415 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2017_0fb2d415/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2017_0fb2d415/datapackage.json`).
