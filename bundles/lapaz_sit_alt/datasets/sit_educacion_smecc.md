---
type: "Dataset"
title: "Educacion Publica (SMECC)"
description: "Base de unidades educativas de la Secretaria Municipal de Educación y Cultura Ciudadana"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_educacion_smecc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_educacion_smecc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacion_smecc/metadata.json"
    title: "Metadatos de sit:educacion_smecc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacion_smecc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Educacion Publica (SMECC)"
    alt_label:
      - "sit:educacion_smecc"
      - "geodatosbolivia_lapaz_sit_alt_sit_educacion_smecc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_educacion_smecc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29873
      sha256: "233febdfada9c2487ad35f329ef3402c93d4b07b068850756c5988014b92e8e9"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_educacion_smecc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 167750
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_educacion_smecc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28794
      sha256: "2dddf932a69eb0ca5e58b00c68f972613f3d8f8cd468e63acd1f24e5ee50a9bf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacion_smecc/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacion_smecc/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacion_smecc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.166845, -16.589425, -67.670009, -15.667778]
---

# Educacion Publica (SMECC)

Base de unidades educativas de la Secretaria Municipal de Educación y Cultura Ciudadana

## Ficha técnica

- **Capa original:** `sit:educacion_smecc`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_educacion_smecc`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_educacion_smecc)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 379
- **Extensión WGS84:** `[-68.166845, -16.589425, -67.670009, -15.667778]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacion_smecc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_educacion_smecc) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_educacion_smecc`).
[^metadata]: Metadatos de sit:educacion_smecc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacion_smecc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_educacion_smecc/datapackage.json`).
