---
type: "Dataset"
title: "Espejo de Agua del Lago Uru Uru 20-11-2024"
description: "Representación geoespacial del espejo de agua del lago Uru Uru, ubicado en el departamento de Oruro, Bolivia, correspondiente a la fecha 31-12-2016. La capa delimita la extensión superficial del cuerpo de agua, permitiendo identificar su distribución espacial y analizar las variaciones de su superf…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_luu_20112024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_luu_20112024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_luu_20112024/metadata.json"
    title: "Metadatos de geonode:luu_20112024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_luu_20112024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Espejo de Agua del Lago Uru Uru 20-11-2024"
    alt_label:
      - "geonode:luu_20112024"
      - "geodatosbolivia_presidencia_geobolivia_geonode_luu_20112024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_luu_20112024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 430159
      sha256: "fd6c648df02003217dd648ceee014387080c659e9ed63d2191cbd2e904e53fcb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_luu_20112024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1106021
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_luu_20112024/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_luu_20112024/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_luu_20112024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.118527, -18.177012, -67.06483, -18.060251]
---

# Espejo de Agua del Lago Uru Uru 20-11-2024

Representación geoespacial del espejo de agua del lago Uru Uru, ubicado en el departamento de Oruro, Bolivia, correspondiente a la fecha 31-12-2016. La capa delimita la extensión superficial del cuerpo de agua, permitiendo identificar su distribución espacial y analizar las variaciones de su superficie a lo largo del tiempo.

## Ficha técnica

- **Capa original:** `geonode:luu_20112024`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_luu_20112024`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_luu_20112024)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.118527, -18.177012, -67.06483, -18.060251]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_luu_20112024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_luu_20112024) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_luu_20112024`).
[^metadata]: Metadatos de geonode:luu_20112024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_luu_20112024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_luu_20112024/datapackage.json`).
