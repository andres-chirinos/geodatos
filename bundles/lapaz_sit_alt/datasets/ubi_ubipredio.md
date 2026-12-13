---
type: "Dataset"
title: "Predio Unidad de Bienes Inmuebles"
description: "Capa vectorial ubi:ubipredio de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubipredio"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_ubipredio)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipredio/metadata.json"
    title: "Metadatos de ubi:ubipredio en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipredio/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Predio Unidad de Bienes Inmuebles"
    alt_label:
      - "ubi:ubipredio"
      - "geodatosbolivia_lapaz_sit_alt_ubi_ubipredio"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubipredio/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6608394
      sha256: "2119a5abb30cd9564b0b1966b9794cf83668c27465e5197bcd0413e9ff1793e5"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubipredio/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23646309
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubipredio/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 745814
      sha256: "27d921d8399d46ac91b479aa7f2985297c115663f0b1a4e1183a91887cb25388"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipredio/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipredio/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipredio/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170934, -16.600872, -67.656207, -15.667501]
---

# Predio Unidad de Bienes Inmuebles

Capa vectorial ubi:ubipredio de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ubi:ubipredio`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_ubi_ubipredio`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubipredio)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 8839
- **Extensión WGS84:** `[-68.170934, -16.600872, -67.656207, -15.667501]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipredio/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_ubipredio) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubipredio`).
[^metadata]: Metadatos de ubi:ubipredio en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipredio/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipredio/datapackage.json`).
