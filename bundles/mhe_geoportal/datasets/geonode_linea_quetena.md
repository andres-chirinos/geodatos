---
type: "Dataset"
title: "Linea_Quetena"
description: "Capa vectorial geonode:Linea_Quetena de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_linea_quetena"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_linea_quetena)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_linea_quetena/metadata.json"
    title: "Metadatos de geonode:Linea_Quetena en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_linea_quetena/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Linea_Quetena"
    alt_label:
      - "geonode:Linea_Quetena"
      - "geodatosbolivia_mhe_geoportal_geonode_linea_quetena"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_linea_quetena/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3179
      sha256: "eeab24285d2bd0453e7cade3fe8cbb3d2d8ed9aff60a37a5c749ae91e997ae57"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_linea_quetena/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1229
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_linea_quetena/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18713
      sha256: "55675ef844ccc3355bc2e631af7e6b6f4a3fbbcadc8971ed91a8e4cd008f3158"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_linea_quetena/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_linea_quetena/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_linea_quetena/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.3233, -22.25286, -67.13676, -22.12577]
---

# Linea_Quetena

Capa vectorial geonode:Linea_Quetena de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Linea_Quetena`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_linea_quetena`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_linea_quetena)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.3233, -22.25286, -67.13676, -22.12577]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_linea_quetena/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_linea_quetena) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_linea_quetena`).
[^metadata]: Metadatos de geonode:Linea_Quetena en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_linea_quetena/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_linea_quetena/datapackage.json`).
