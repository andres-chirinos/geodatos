---
type: "Dataset"
title: "vwLevProgramacionSector"
description: "Capa vectorial lev:vwLevProgramacionSector de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_vwlevprogramacionsector"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_vwlevprogramacionsector)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevprogramacionsector/metadata.json"
    title: "Metadatos de lev:vwLevProgramacionSector en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevprogramacionsector/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vwLevProgramacionSector"
    alt_label:
      - "lev:vwLevProgramacionSector"
      - "geodatosbolivia_lapaz_sit_alt_lev_vwlevprogramacionsector"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_vwlevprogramacionsector/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1838998
      sha256: "a833dc6d57603c7fdd5cba2ba3f53b42e79dfa25ee6c66d2afdd2cdb21851e39"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_vwlevprogramacionsector/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9583669
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_vwlevprogramacionsector/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1315400
      sha256: "0012aef06b82ba24432ce6c8649e1b90cec35a6bfc87a1ac84cc33e74a21d322"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevprogramacionsector/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevprogramacionsector/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevprogramacionsector/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17115, -16.638982, -68.01883, -16.418712]
---

# vwLevProgramacionSector

Capa vectorial lev:vwLevProgramacionSector de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lev:vwLevProgramacionSector`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lev_vwlevprogramacionsector`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_vwlevprogramacionsector)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 10971
- **Extensión WGS84:** `[-68.17115, -16.638982, -68.01883, -16.418712]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevprogramacionsector/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_vwlevprogramacionsector) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_vwlevprogramacionsector`).
[^metadata]: Metadatos de lev:vwLevProgramacionSector en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevprogramacionsector/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevprogramacionsector/datapackage.json`).
