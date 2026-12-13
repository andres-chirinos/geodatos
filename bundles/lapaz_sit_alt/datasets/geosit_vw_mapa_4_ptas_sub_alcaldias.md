---
type: "Dataset"
title: "vw_mapa_4_ptas_sub_alcaldias"
description: "Capa vectorial geosit:vw_mapa_4_ptas_sub_alcaldias de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_vw_mapa_4_ptas_sub_alcaldias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_geosit_vw_mapa_4_ptas_sub_alcaldias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_vw_mapa_4_ptas_sub_alcaldias/metadata.json"
    title: "Metadatos de geosit:vw_mapa_4_ptas_sub_alcaldias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_vw_mapa_4_ptas_sub_alcaldias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vw_mapa_4_ptas_sub_alcaldias"
    alt_label:
      - "geosit:vw_mapa_4_ptas_sub_alcaldias"
      - "geodatosbolivia_lapaz_sit_alt_geosit_vw_mapa_4_ptas_sub_alcaldias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_vw_mapa_4_ptas_sub_alcaldias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 179903
      sha256: "8c250e4621d97d3346c531a49e03f2e0ef2624c8e83366440dc575ffd10ed96d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_vw_mapa_4_ptas_sub_alcaldias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1401899
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_vw_mapa_4_ptas_sub_alcaldias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 82542
      sha256: "bcf4f45d7fc317be918eb5ab71c62ea7842519c169c3558fb64b088a7bc48071"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_vw_mapa_4_ptas_sub_alcaldias/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_vw_mapa_4_ptas_sub_alcaldias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_vw_mapa_4_ptas_sub_alcaldias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170403, -16.602893, -68.033305, -16.441583]
---

# vw_mapa_4_ptas_sub_alcaldias

Capa vectorial geosit:vw_mapa_4_ptas_sub_alcaldias de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geosit:vw_mapa_4_ptas_sub_alcaldias`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_geosit_vw_mapa_4_ptas_sub_alcaldias`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_vw_mapa_4_ptas_sub_alcaldias)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1641
- **Extensión WGS84:** `[-68.170403, -16.602893, -68.033305, -16.441583]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_vw_mapa_4_ptas_sub_alcaldias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_geosit_vw_mapa_4_ptas_sub_alcaldias) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_vw_mapa_4_ptas_sub_alcaldias`).
[^metadata]: Metadatos de geosit:vw_mapa_4_ptas_sub_alcaldias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_vw_mapa_4_ptas_sub_alcaldias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_vw_mapa_4_ptas_sub_alcaldias/datapackage.json`).
