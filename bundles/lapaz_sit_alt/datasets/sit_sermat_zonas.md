---
type: "Dataset"
title: "SERMAT Zonas"
description: "Jurisdicción Zonas SERMAT DATF"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_sermat_zonas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_sermat_zonas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sermat_zonas/metadata.json"
    title: "Metadatos de sit:sermat_zonas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sermat_zonas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "SERMAT Zonas"
    alt_label:
      - "sit:sermat_zonas"
      - "geodatosbolivia_lapaz_sit_alt_sit_sermat_zonas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_sermat_zonas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 55032
      sha256: "b025b296775c55be942c46f8e27ce023cde56d69efe4a9c32032f5d043d780e7"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_sermat_zonas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 179240
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_sermat_zonas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 54299
      sha256: "48109e014fa8612ab665d626b2e889148566898a07600fd4f08dec3c608e3330"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sermat_zonas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sermat_zonas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sermat_zonas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17166, -16.608977, -68.01973, -16.42464]
---

# SERMAT Zonas

Jurisdicción Zonas SERMAT DATF

## Ficha técnica

- **Capa original:** `sit:sermat_zonas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_sermat_zonas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_sermat_zonas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.17166, -16.608977, -68.01973, -16.42464]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sermat_zonas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_sermat_zonas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_sermat_zonas`).
[^metadata]: Metadatos de sit:sermat_zonas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sermat_zonas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sermat_zonas/datapackage.json`).
