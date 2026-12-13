---
type: "Dataset"
title: "Manzanas ciudad de La Paz"
description: "Recopilación de manzanas de fuentes varias, para el mapa de La Paz."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_manzanas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_manzanas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_manzanas/metadata.json"
    title: "Metadatos de sit:manzanas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_manzanas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Manzanas ciudad de La Paz"
    alt_label:
      - "sit:manzanas"
      - "geodatosbolivia_lapaz_sit_alt_sit_manzanas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_manzanas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11265322
      sha256: "fcdf159d2f742e5f81a391c404c58abeb4a56bdf883b20da74316d056a43ff3c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_manzanas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 46371264
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_manzanas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1764495
      sha256: "047d9055e0e157ae2db74f0bb32fd25ff82caecfa6efe7c89f5d306b78dcc85b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_manzanas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_manzanas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_manzanas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170934, -16.603663, -67.656207, -15.667501]
---

# Manzanas ciudad de La Paz

Recopilación de manzanas de fuentes varias, para el mapa de La Paz.

## Ficha técnica

- **Capa original:** `sit:manzanas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_manzanas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_manzanas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 12880
- **Extensión WGS84:** `[-68.170934, -16.603663, -67.656207, -15.667501]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_manzanas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_manzanas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_manzanas`).
[^metadata]: Metadatos de sit:manzanas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_manzanas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_manzanas/datapackage.json`).
