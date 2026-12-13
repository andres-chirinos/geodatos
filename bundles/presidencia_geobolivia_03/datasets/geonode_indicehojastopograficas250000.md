---
type: "Dataset"
title: "Mapa índice de hojas topograficas escala 1:250000 - IGM"
description: "Cobertura de hojas topográficas del territorio nacional, elaborado en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia, en base a la distribución de hojas topográficas generadas a escala 1:250000 en el año 2003."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas250000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas250000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas250000/metadata.json"
    title: "Metadatos de geonode:indicehojastopograficas250000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas250000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa índice de hojas topograficas escala 1:250000 - IGM"
    alt_label:
      - "geonode:indicehojastopograficas250000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas250000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas250000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9891
      sha256: "3a316f70fed5bb1ed074cac9db0d122ff451e0bb9f1481c17b718ab3a3d4af0b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas250000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 42860
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas250000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45713
      sha256: "7fb8bff66fe41a5ea48d951f1ca2711f60569ffdd26b06b5e928c9d603232828"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas250000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas250000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas250000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.499841, -23.003942, -56.999046, -9.00378]
---

# Mapa índice de hojas topograficas escala 1:250000 - IGM

Cobertura de hojas topográficas del territorio nacional,   elaborado en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia, en base a la distribución de hojas topográficas generadas a escala 1:250000 en el año 2003.

## Ficha técnica

- **Capa original:** `geonode:indicehojastopograficas250000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas250000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas250000)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 88
- **Extensión WGS84:** `[-70.499841, -23.003942, -56.999046, -9.00378]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas250000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas250000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas250000`).
[^metadata]: Metadatos de geonode:indicehojastopograficas250000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas250000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas250000/datapackage.json`).
