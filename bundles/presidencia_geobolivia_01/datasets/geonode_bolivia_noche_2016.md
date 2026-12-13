---
type: "Dataset"
title: "Luces Nocturnas Bolivia 2016"
description: "El mapa muestra las luces nocturnas en el territorio nacional el año 2016, datos elaborados a partir de imágenes compuestas de radiancia promedio mensual que utilizan datos nocturnos de la Banda de día / noche (DNB) de Radiometer Vising Infrared Imaging Suite (VIIRS). Producto generado por el Grupo…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2016/metadata.json"
    title: "Metadatos de geonode:bolivia_noche_2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Luces Nocturnas Bolivia 2016"
    alt_label:
      - "geonode:bolivia_noche_2016"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 155849
      sha256: "a5031011c4a8f5afea0f8ff6b78639150e20a95dc4dc86ed595d51de1360604e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 531259
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 84995
      sha256: "4bbadc375bd4c1451d2530800c97d0ee1a341a161f862f4980bb32c2eda358fa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574807, -22.752322, -57.698092, -9.703813]
---

# Luces Nocturnas Bolivia 2016

El mapa muestra las luces nocturnas en el territorio nacional el año 2016, datos elaborados a partir de imágenes compuestas de radiancia promedio mensual que utilizan datos nocturnos de la Banda de día / noche (DNB) de Radiometer Vising Infrared Imaging Suite (VIIRS). Producto generado por el Grupo de Observación de la Tierra, Centro Nacional de Datos Geofísicos de NOAA. Disponibles en Google Earth Engine. Información obtenida del Viceministerio de Electricidad y Energías Alternativas a octubre 2019.

## Ficha técnica

- **Capa original:** `geonode:bolivia_noche_2016`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2016`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2016)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1475
- **Extensión WGS84:** `[-69.574807, -22.752322, -57.698092, -9.703813]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2016) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2016`).
[^metadata]: Metadatos de geonode:bolivia_noche_2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2016/datapackage.json`).
