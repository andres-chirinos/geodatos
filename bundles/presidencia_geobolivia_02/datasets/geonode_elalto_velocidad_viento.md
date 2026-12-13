---
type: "Dataset"
title: "Mapa Velocidad del Viento Municipio El Alto 2015"
description: "La información geográfica muestra la Velocidad del Viento en El Municipio de El Alto. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_velocidad_viento"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_velocidad_viento)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_velocidad_viento/metadata.json"
    title: "Metadatos de geonode:elalto_velocidad_viento en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_velocidad_viento/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Velocidad del Viento Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_velocidad_viento"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_velocidad_viento"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_velocidad_viento/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29853
      sha256: "fe0125f2f8580a104464602fbd34ca57cb4a8b41c9a64b99c364b395815742de"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_velocidad_viento/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 53090
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_velocidad_viento/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27932
      sha256: "510123367adf275b0458d81e8fc933e6c833c44e70ee97591f9efa2c59a0a268"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_velocidad_viento/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_velocidad_viento/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_velocidad_viento/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.434373, -16.710585, -68.112691, -16.273929]
---

# Mapa Velocidad del Viento Municipio El Alto 2015

La información geográfica muestra la Velocidad del Viento en El Municipio de El Alto. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_velocidad_viento`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_velocidad_viento`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_velocidad_viento)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-68.434373, -16.710585, -68.112691, -16.273929]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_velocidad_viento/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_velocidad_viento) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_velocidad_viento`).
[^metadata]: Metadatos de geonode:elalto_velocidad_viento en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_velocidad_viento/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_velocidad_viento/datapackage.json`).
