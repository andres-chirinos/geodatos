---
type: "Dataset"
title: "Líneas Aereas"
description: "Agencia La Paz Maravillosa, Lineas Aéreas"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_lineasaereas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_lineasaereas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_lineasaereas/metadata.json"
    title: "Metadatos de lpm:lineasaereas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_lineasaereas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Líneas Aereas"
    alt_label:
      - "lpm:lineasaereas"
      - "geodatosbolivia_lapaz_sit_lpm_lineasaereas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_lineasaereas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5946
      sha256: "17ea79701c094604c18f7bda29c7d815a3b661e51079a8210ac3fd3a44f75b42"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_lineasaereas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11066
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_lineasaereas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18466
      sha256: "1971b1351811363e256ca98495d9565c3b1d95899b93a94fbec5ac713edadff8"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_lineasaereas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_lineasaereas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_lineasaereas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.137506, -16.545254, -68.078783, -16.492941]
---

# Líneas Aereas

Agencia La Paz Maravillosa, Lineas Aéreas

## Ficha técnica

- **Capa original:** `lpm:lineasaereas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lpm_lineasaereas`](https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_lineasaereas)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 24
- **Extensión WGS84:** `[-68.137506, -16.545254, -68.078783, -16.492941]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_lineasaereas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_lineasaereas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_lineasaereas`).
[^metadata]: Metadatos de lpm:lineasaereas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_lineasaereas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_lineasaereas/datapackage.json`).
