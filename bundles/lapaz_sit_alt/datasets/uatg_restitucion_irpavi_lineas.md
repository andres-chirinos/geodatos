---
type: "Dataset"
title: "Restitucion Irpavi Lineas"
description: "Capa vectorial uatg:restitucion_irpavi_lineas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_lineas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_lineas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_restitucion_irpavi_lineas/metadata.json"
    title: "Metadatos de uatg:restitucion_irpavi_lineas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_restitucion_irpavi_lineas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Restitucion Irpavi Lineas"
    alt_label:
      - "uatg:restitucion_irpavi_lineas"
      - "geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_lineas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_lineas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1402668
      sha256: "14a7e107e2e5618f5a91f804e310b99beb0ef325159baf988b3c58248a7b80e2"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_lineas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8686984
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_lineas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 493328
      sha256: "2a80767b9a1a19158cd2e7b3b11967d407a1325e82970f836e1fd63a749172a3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_restitucion_irpavi_lineas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_restitucion_irpavi_lineas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_restitucion_irpavi_lineas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.093121, -16.538931, -68.078281, -16.492725]
---

# Restitucion Irpavi Lineas

Capa vectorial uatg:restitucion_irpavi_lineas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `uatg:restitucion_irpavi_lineas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_lineas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_lineas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 13555
- **Extensión WGS84:** `[-68.093121, -16.538931, -68.078281, -16.492725]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_restitucion_irpavi_lineas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_lineas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_lineas`).
[^metadata]: Metadatos de uatg:restitucion_irpavi_lineas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_restitucion_irpavi_lineas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_restitucion_irpavi_lineas/datapackage.json`).
