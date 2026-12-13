---
type: "Dataset"
title: "vwDatosCarpetaGeomFoto"
description: "Capa vectorial archivo:vwDatosCarpetaGeomFoto de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_archivo_vwdatoscarpetageomfoto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_archivo_vwdatoscarpetageomfoto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_vwdatoscarpetageomfoto/metadata.json"
    title: "Metadatos de archivo:vwDatosCarpetaGeomFoto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_vwdatoscarpetageomfoto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vwDatosCarpetaGeomFoto"
    alt_label:
      - "archivo:vwDatosCarpetaGeomFoto"
      - "geodatosbolivia_lapaz_sit_alt_archivo_vwdatoscarpetageomfoto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_archivo_vwdatoscarpetageomfoto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8358
      sha256: "133267b8e2595ec6bf7b7a9f3562276783ac64a8643987e24f706c981f50d0e8"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_archivo_vwdatoscarpetageomfoto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20593
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_archivo_vwdatoscarpetageomfoto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21472
      sha256: "1400b3491b165fcec4a92685c6409800d3a7c175187ffbe93f9fb0bf52f1d01b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_vwdatoscarpetageomfoto/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_vwdatoscarpetageomfoto/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_vwdatoscarpetageomfoto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.15151, -16.564884, -68.096388, -16.449963]
---

# vwDatosCarpetaGeomFoto

Capa vectorial archivo:vwDatosCarpetaGeomFoto de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `archivo:vwDatosCarpetaGeomFoto`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_archivo_vwdatoscarpetageomfoto`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_archivo_vwdatoscarpetageomfoto)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 30
- **Extensión WGS84:** `[-68.15151, -16.564884, -68.096388, -16.449963]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_vwdatoscarpetageomfoto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_archivo_vwdatoscarpetageomfoto) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_archivo_vwdatoscarpetageomfoto`).
[^metadata]: Metadatos de archivo:vwDatosCarpetaGeomFoto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_vwdatoscarpetageomfoto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_vwdatoscarpetageomfoto/datapackage.json`).
