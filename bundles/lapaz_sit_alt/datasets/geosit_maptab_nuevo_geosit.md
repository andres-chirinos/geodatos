---
type: "Dataset"
title: "maptab_nuevo_geosit"
description: "Capa vectorial geosit:maptab_nuevo_geosit de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_maptab_nuevo_geosit"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_geosit_maptab_nuevo_geosit)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_maptab_nuevo_geosit/metadata.json"
    title: "Metadatos de geosit:maptab_nuevo_geosit en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_maptab_nuevo_geosit/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "maptab_nuevo_geosit"
    alt_label:
      - "geosit:maptab_nuevo_geosit"
      - "geodatosbolivia_lapaz_sit_alt_geosit_maptab_nuevo_geosit"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_maptab_nuevo_geosit/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6105
      sha256: "f1a06ffc935b63e2bb315f15bcefba2992d7a0bb5401882923e8e74ca98697ba"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_maptab_nuevo_geosit/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12690
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_maptab_nuevo_geosit/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18860
      sha256: "2920cbe91ddce61d70eeaa710112b96fc69b96f75af01ecfbcd82610bdee9e92"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_maptab_nuevo_geosit/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_maptab_nuevo_geosit/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_maptab_nuevo_geosit/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169241, -16.497165, -68.13181, -16.458743]
---

# maptab_nuevo_geosit

Capa vectorial geosit:maptab_nuevo_geosit de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geosit:maptab_nuevo_geosit`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_geosit_maptab_nuevo_geosit`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_maptab_nuevo_geosit)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-68.169241, -16.497165, -68.13181, -16.458743]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_maptab_nuevo_geosit/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_geosit_maptab_nuevo_geosit) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_maptab_nuevo_geosit`).
[^metadata]: Metadatos de geosit:maptab_nuevo_geosit en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_maptab_nuevo_geosit/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_maptab_nuevo_geosit/datapackage.json`).
