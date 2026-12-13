---
type: "Dataset"
title: "Luces Nocturnas Bolivia 2017"
description: "El mapa muestra las luces nocturnas en el territorio nacional el año 2017, datos elaborados a partir de imágenes compuestas de radiancia promedio mensual que utilizan datos nocturnos de la Banda de día / noche (DNB) de Radiometer Vising Infrared Imaging Suite (VIIRS). Producto generado por el Grupo…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2017/metadata.json"
    title: "Metadatos de geonode:bolivia_noche_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Luces Nocturnas Bolivia 2017"
    alt_label:
      - "geonode:bolivia_noche_2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 185696
      sha256: "8bab5c701073b9bd81e3e32907a86779a7af61edcb254439d7aab719101b2a1a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 642266
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 97867
      sha256: "2ededcfaf30c8c60f30fdcb392b1adcc5173eacb02d1215e8741a1fe3d1e1bb8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574807, -22.751617, -57.598453, -9.703248]
---

# Luces Nocturnas Bolivia 2017

El mapa muestra las luces nocturnas en el territorio nacional el año 2017, datos elaborados a partir de imágenes compuestas de radiancia promedio mensual que utilizan datos nocturnos de la Banda de día / noche (DNB) de Radiometer Vising Infrared Imaging Suite (VIIRS). Producto generado por el Grupo de Observación de la Tierra, Centro Nacional de Datos Geofísicos de NOAA. Disponibles en Google Earth Engine. Información obtenida del Viceministerio de Electricidad y Energías Alternativas a octubre 2019.

## Ficha técnica

- **Capa original:** `geonode:bolivia_noche_2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2017)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1806
- **Extensión WGS84:** `[-69.574807, -22.751617, -57.598453, -9.703248]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2017`).
[^metadata]: Metadatos de geonode:bolivia_noche_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2017/datapackage.json`).
