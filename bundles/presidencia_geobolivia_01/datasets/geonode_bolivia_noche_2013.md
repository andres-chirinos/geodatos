---
type: "Dataset"
title: "Luces Nocturnas Bolivia 2013"
description: "El mapa muestra las luces nocturnas en el territorio nacional el año 2013, datos elaborados a partir de imágenes compuestas de radiancia promedio mensual que utilizan datos nocturnos de la Banda de día / noche (DNB) de Radiometer Vising Infrared Imaging Suite (VIIRS). Producto generado por el Grupo…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2013"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2013)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2013/metadata.json"
    title: "Metadatos de geonode:bolivia_noche_2013 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2013/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Luces Nocturnas Bolivia 2013"
    alt_label:
      - "geonode:bolivia_noche_2013"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2013"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2013/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 132386
      sha256: "3899e42b2045d70e3af42b6d552c1bf7bfc4c547e22265763c86ed24cef217b4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2013/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 450326
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2013/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 75791
      sha256: "bf0411ba811c5c1fa109187724766c134ba920a2d3c57a0f77a7e4f62f8c2c1d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2013/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2013/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2013/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.571973, -22.749835, -57.691165, -9.781598]
---

# Luces Nocturnas Bolivia 2013

El mapa muestra las luces nocturnas en el territorio nacional el año 2013, datos elaborados a partir de imágenes compuestas de radiancia promedio mensual que utilizan datos nocturnos de la Banda de día / noche (DNB) de Radiometer Vising Infrared Imaging Suite (VIIRS). Producto generado por el Grupo de Observación de la Tierra, Centro Nacional de Datos Geofísicos de NOAA. Disponibles en Google Earth Engine. Información obtenida del Viceministerio de Electricidad y Energías Alternativas a octubre 2019

## Ficha técnica

- **Capa original:** `geonode:bolivia_noche_2013`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2013`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2013)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1198
- **Extensión WGS84:** `[-69.571973, -22.749835, -57.691165, -9.781598]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2013/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2013) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2013`).
[^metadata]: Metadatos de geonode:bolivia_noche_2013 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2013/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2013/datapackage.json`).
