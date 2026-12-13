---
type: "Dataset"
title: "vw_mapa_4_ptas_sub_alcaldias"
description: "Capa vectorial geosit:vw_mapa_4_ptas_sub_alcaldias de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_geosit_vw_mapa_4_ptas_sub_alcaldias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_geosit_vw_mapa_4_ptas_sub_alcaldias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_vw_mapa_4_ptas_sub_alcaldias/metadata.json"
    title: "Metadatos de geosit:vw_mapa_4_ptas_sub_alcaldias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_vw_mapa_4_ptas_sub_alcaldias/datapackage.json"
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
      - "geodatosbolivia_lapaz_sit_geosit_vw_mapa_4_ptas_sub_alcaldias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_geosit_vw_mapa_4_ptas_sub_alcaldias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 180235
      sha256: "93ca7792318d201c2c3ea8bcf607c7abc22cedae0a2fa9912869f8772cccd201"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_geosit_vw_mapa_4_ptas_sub_alcaldias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1399848
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_geosit_vw_mapa_4_ptas_sub_alcaldias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 82496
      sha256: "d72530dfdef5e5ede36f2fc89474d39dd2043d75f49ec87879bdfbff02711921"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_vw_mapa_4_ptas_sub_alcaldias/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_vw_mapa_4_ptas_sub_alcaldias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_vw_mapa_4_ptas_sub_alcaldias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170403, -16.602893, -68.033305, -16.441583]
---

# vw_mapa_4_ptas_sub_alcaldias

Capa vectorial geosit:vw_mapa_4_ptas_sub_alcaldias de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geosit:vw_mapa_4_ptas_sub_alcaldias`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_geosit_vw_mapa_4_ptas_sub_alcaldias`](https://archive.org/details/geodatosbolivia_lapaz_sit_geosit_vw_mapa_4_ptas_sub_alcaldias)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1641
- **Extensión WGS84:** `[-68.170403, -16.602893, -68.033305, -16.441583]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_vw_mapa_4_ptas_sub_alcaldias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_geosit_vw_mapa_4_ptas_sub_alcaldias) (`https://archive.org/details/geodatosbolivia_lapaz_sit_geosit_vw_mapa_4_ptas_sub_alcaldias`).
[^metadata]: Metadatos de geosit:vw_mapa_4_ptas_sub_alcaldias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_vw_mapa_4_ptas_sub_alcaldias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_vw_mapa_4_ptas_sub_alcaldias/datapackage.json`).
