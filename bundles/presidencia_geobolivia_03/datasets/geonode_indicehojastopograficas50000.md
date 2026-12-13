---
type: "Dataset"
title: "Mapa indice de hojas topograficas escala 1:50000 - IGM"
description: "Cobertura de hojas topográficas del territorio nacional, preparado en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia, en base a la distribución de hojas topográficas generadas a escala 1:50000 en el año 2003."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas50000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas50000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas50000/metadata.json"
    title: "Metadatos de geonode:indicehojastopograficas50000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas50000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa indice de hojas topograficas escala 1:50000 - IGM"
    alt_label:
      - "geonode:indicehojastopograficas50000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas50000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas50000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 194198
      sha256: "33250a0e9e9250e05acb8597619288f1449747e41f6639d2fec53d6117294104"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas50000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1193938
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas50000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 160090
      sha256: "2081bfeec76bc89bf2de8bb12d74494dd4dbcae7fd27e092cfeb28bf598c0600"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas50000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas50000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas50000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.753252, -23.00067, -57.252756, -9.500506]
---

# Mapa indice de hojas topograficas escala 1:50000 - IGM

Cobertura de hojas topográficas del territorio nacional,   preparado en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia, en base a la distribución de hojas topográficas generadas a escala 1:50000 en el año 2003.

## Ficha técnica

- **Capa original:** `geonode:indicehojastopograficas50000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas50000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas50000)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2380
- **Extensión WGS84:** `[-69.753252, -23.00067, -57.252756, -9.500506]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas50000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas50000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_indicehojastopograficas50000`).
[^metadata]: Metadatos de geonode:indicehojastopograficas50000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas50000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_indicehojastopograficas50000/datapackage.json`).
