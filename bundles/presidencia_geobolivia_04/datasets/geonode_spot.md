---
type: "Dataset"
title: "Indice de Imagenes Satelitales SPOT de Bolivia"
description: "Mosaico de polígonos que indican las diferentes imágenes satelitales SPOT que cubren el territorio boliviano."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_spot"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_spot)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_spot/metadata.json"
    title: "Metadatos de geonode:spot en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_spot/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Indice de Imagenes Satelitales SPOT de Bolivia"
    alt_label:
      - "geonode:spot"
      - "geodatosbolivia_presidencia_geobolivia_geonode_spot"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_spot/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42092
      sha256: "e74bbc0a27b1774ab2fdaf790a085bd3f6b41f039e7c47b2c41dc32089d3f8c2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_spot/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 238879
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_spot/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 98506
      sha256: "7508917423f86648c4390b6ddcc8215261999e803c7236abc3e962f769a3c7fa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_spot/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_spot/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_spot/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.039514, -22.979572, -57.044792, -9.63562]
---

# Indice de Imagenes Satelitales SPOT de Bolivia

Mosaico de polígonos que indican las diferentes imágenes satelitales SPOT que cubren el territorio boliviano.

## Ficha técnica

- **Capa original:** `geonode:spot`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_spot`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_spot)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 445
- **Extensión WGS84:** `[-70.039514, -22.979572, -57.044792, -9.63562]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_spot/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_spot) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_spot`).
[^metadata]: Metadatos de geonode:spot en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_spot/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_spot/datapackage.json`).
