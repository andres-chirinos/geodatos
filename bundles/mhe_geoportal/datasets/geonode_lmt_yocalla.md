---
type: "Dataset"
title: "LMT_Yocalla"
description: "Capa vectorial geonode:LMT_Yocalla de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmt_yocalla"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lmt_yocalla)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_yocalla/metadata.json"
    title: "Metadatos de geonode:LMT_Yocalla en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_yocalla/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LMT_Yocalla"
    alt_label:
      - "geonode:LMT_Yocalla"
      - "geodatosbolivia_mhe_geoportal_geonode_lmt_yocalla"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmt_yocalla/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 45470
      sha256: "570f4fd8f2523ee1a76178923d84744637a1d3a9b1103526554b01d1e18b9f91"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmt_yocalla/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 116954
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmt_yocalla/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48045
      sha256: "30fb1bb46ffe82a3d17ca326970a786a00cd024446fdf3753a1cac87bbd8f400"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_yocalla/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_yocalla/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_yocalla/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.1925, -19.576669, -65.713867, -18.99239]
---

# LMT_Yocalla

Capa vectorial geonode:LMT_Yocalla de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:LMT_Yocalla`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_lmt_yocalla`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmt_yocalla)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 56
- **Extensión WGS84:** `[-66.1925, -19.576669, -65.713867, -18.99239]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_yocalla/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lmt_yocalla) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmt_yocalla`).
[^metadata]: Metadatos de geonode:LMT_Yocalla en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_yocalla/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_yocalla/datapackage.json`).
