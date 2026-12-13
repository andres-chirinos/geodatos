---
type: "Dataset"
title: "Luces Nocturnas Bolivia (2013)"
description: "Información geoespacial que muestra las luces nocturnas en el territorio nacional el año 2013, datos elaborados a partir de imágenes compuestas de radiancia promedio mensual que utilizan datos nocturnos de la Banda de día / noche (DNB) de Radiometer Vising Infrared Imaging Suite (VIIRS). Producto g…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2013_7e0e101b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2013_7e0e101b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2013_7e0e101b/metadata.json"
    title: "Metadatos de geonode:bolivia_noche_2013_7e0e101b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2013_7e0e101b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Luces Nocturnas Bolivia (2013)"
    alt_label:
      - "geonode:bolivia_noche_2013_7e0e101b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2013_7e0e101b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2013_7e0e101b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 124590
      sha256: "70bb8ba8ac2f01511337125f7054cb3e4ca42dce025c1949e3ab71c2671e4218"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2013_7e0e101b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 469284
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2013_7e0e101b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 75954
      sha256: "c0d24925976c3d2fdcb87ad1c1ed187e34791ae1d14405c7d51001bdbb41ebf7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2013_7e0e101b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2013_7e0e101b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2013_7e0e101b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.571973, -22.749835, -57.691165, -9.781598]
---

# Luces Nocturnas Bolivia (2013)

Información geoespacial que muestra las luces nocturnas en el territorio nacional el año 2013, datos elaborados a partir de imágenes compuestas de radiancia promedio mensual que utilizan datos nocturnos de la Banda de día / noche (DNB) de Radiometer Vising Infrared Imaging Suite (VIIRS). Producto generado por el Grupo de Observación de la Tierra, Centro Nacional de Datos Geofísicos de NOAA. Disponibles en Google Earth Engine. Información obtenida del Viceministerio de Electricidad y Energías Alternativas a octubre 2019

## Ficha técnica

- **Capa original:** `geonode:bolivia_noche_2013_7e0e101b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2013_7e0e101b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2013_7e0e101b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1198
- **Extensión WGS84:** `[-69.571973, -22.749835, -57.691165, -9.781598]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2013_7e0e101b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2013_7e0e101b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2013_7e0e101b`).
[^metadata]: Metadatos de geonode:bolivia_noche_2013_7e0e101b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2013_7e0e101b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2013_7e0e101b/datapackage.json`).
