---
type: "Dataset"
title: "Luces Nocturnas Bolivia (2014)"
description: "Información geoespacial de las luces nocturnas en el territorio nacional el año 2014, datos elaborados a partir de imágenes compuestas de radiancia promedio mensual que utilizan datos nocturnos de la Banda de día / noche (DNB) de Radiometer Vising Infrared Imaging Suite (VIIRS). Producto generado p…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2014_026fb96d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2014_026fb96d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2014_026fb96d/metadata.json"
    title: "Metadatos de geonode:bolivia_noche_2014_026fb96d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2014_026fb96d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Luces Nocturnas Bolivia (2014)"
    alt_label:
      - "geonode:bolivia_noche_2014_026fb96d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2014_026fb96d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2014_026fb96d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 115808
      sha256: "a1e659b39606d6777eb9d8189f2f8b707d15b3056a4e4053578e53390690ca77"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2014_026fb96d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 426270
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2014_026fb96d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 70279
      sha256: "a7698658dce852d552b3c013b277ed78e5458addf1a025767658fdd4f9836d1b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2014_026fb96d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2014_026fb96d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2014_026fb96d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.455244, -22.807501, -57.691165, -9.781598]
---

# Luces Nocturnas Bolivia (2014)

Información geoespacial de las luces nocturnas en el territorio nacional el año 2014, datos elaborados a partir de imágenes compuestas de radiancia promedio mensual que utilizan datos nocturnos de la Banda de día / noche (DNB) de Radiometer Vising Infrared Imaging Suite (VIIRS). Producto generado por el Grupo de Observación de la Tierra, Centro Nacional de Datos Geofísicos de NOAA. Disponibles en Google Earth Engine. Información obtenida del Viceministerio de Electricidad y Energías Alternativas a octubre 2019.

## Ficha técnica

- **Capa original:** `geonode:bolivia_noche_2014_026fb96d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2014_026fb96d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2014_026fb96d)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1129
- **Extensión WGS84:** `[-69.455244, -22.807501, -57.691165, -9.781598]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2014_026fb96d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2014_026fb96d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_2014_026fb96d`).
[^metadata]: Metadatos de geonode:bolivia_noche_2014_026fb96d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2014_026fb96d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_2014_026fb96d/datapackage.json`).
