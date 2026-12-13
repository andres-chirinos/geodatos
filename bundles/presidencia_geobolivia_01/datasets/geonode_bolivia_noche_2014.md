---
type: "Dataset"
title: "Luces Nocturnas Bolivia 2014"
description: "El mapa muestra las luces nocturnas en el territorio nacional el año 2014, datos elaborados a partir de imágenes compuestas de radiancia promedio mensual que utilizan datos nocturnos de la Banda de día / noche (DNB) de Radiometer Vising Infrared Imaging Suite (VIIRS). Producto generado por el Grupo…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2014"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2014)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2014/metadata.json"
    title: "Metadatos de geonode:bolivia_noche_2014 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2014/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Luces Nocturnas Bolivia 2014"
    alt_label:
      - "geonode:bolivia_noche_2014"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2014"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2014/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 123694
      sha256: "8043969753f340e2a7d372e98dd53a907a4bac9762c836ecb9e57033e149ec94"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2014/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 408834
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2014/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 70189
      sha256: "38bf9cbc352423253504c2ae0e62787c963e28e880e74a18b8e8e1cf5d683eb4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2014/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2014/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2014/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.455244, -22.807501, -57.691165, -9.781598]
---

# Luces Nocturnas Bolivia 2014

El mapa muestra las luces nocturnas en el territorio nacional el año 2014, datos elaborados a partir de imágenes compuestas de radiancia promedio mensual que utilizan datos nocturnos de la Banda de día / noche (DNB) de Radiometer Vising Infrared Imaging Suite (VIIRS). Producto generado por el Grupo de Observación de la Tierra, Centro Nacional de Datos Geofísicos de NOAA. Disponibles en Google Earth Engine. Información obtenida del Viceministerio de Electricidad y Energías Alternativas a octubre 2019.

## Ficha técnica

- **Capa original:** `geonode:bolivia_noche_2014`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2014`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2014)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1129
- **Extensión WGS84:** `[-69.455244, -22.807501, -57.691165, -9.781598]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2014/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2014) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bolivia_noche_2014`).
[^metadata]: Metadatos de geonode:bolivia_noche_2014 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2014/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bolivia_noche_2014/datapackage.json`).
