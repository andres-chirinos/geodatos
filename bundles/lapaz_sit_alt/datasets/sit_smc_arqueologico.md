---
type: "Dataset"
title: "Areas de interes arqueologico"
description: "Areas de interés por potencial presencia de patrimonio arqueológico en subsuelo."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_smc_arqueologico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_smc_arqueologico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_smc_arqueologico/metadata.json"
    title: "Metadatos de sit:smc_arqueologico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_smc_arqueologico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Areas de interes arqueologico"
    alt_label:
      - "sit:smc_arqueologico"
      - "geodatosbolivia_lapaz_sit_alt_sit_smc_arqueologico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_smc_arqueologico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 82782
      sha256: "d2c65caf0bea7b10a533a80710609fdda3c8ae82449d47e9ee850d32bdb1dccd"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_smc_arqueologico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 281086
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_smc_arqueologico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 67879
      sha256: "c278971c9aa31eaf92f044dd24154f16b616afc4dfdde991a1b38e4db04d1b03"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_smc_arqueologico/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_smc_arqueologico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_smc_arqueologico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.152945, -16.569989, -68.024704, -16.421651]
---

# Areas de interes arqueologico

Areas de interés por potencial presencia de patrimonio arqueológico en subsuelo.

## Ficha técnica

- **Capa original:** `sit:smc_arqueologico`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_smc_arqueologico`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_smc_arqueologico)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 109
- **Extensión WGS84:** `[-68.152945, -16.569989, -68.024704, -16.421651]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_smc_arqueologico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_smc_arqueologico) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_smc_arqueologico`).
[^metadata]: Metadatos de sit:smc_arqueologico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_smc_arqueologico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_smc_arqueologico/datapackage.json`).
