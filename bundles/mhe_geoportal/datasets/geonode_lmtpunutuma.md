---
type: "Dataset"
title: "LMTPunutuma"
description: "Capa vectorial geonode:LMTPunutuma de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmtpunutuma"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lmtpunutuma)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtpunutuma/metadata.json"
    title: "Metadatos de geonode:LMTPunutuma en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtpunutuma/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LMTPunutuma"
    alt_label:
      - "geonode:LMTPunutuma"
      - "geodatosbolivia_mhe_geoportal_geonode_lmtpunutuma"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmtpunutuma/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 52854
      sha256: "5803f906a0112d169113bff347c757f724161c5fc445ad5a3e6c25bae512777a"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmtpunutuma/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 156263
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmtpunutuma/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 57080
      sha256: "ebaf0f086b28c2b9233b7af229cf2c75248c3c2cad167ed00c23fd307cb07bcc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtpunutuma/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtpunutuma/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtpunutuma/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.694891, -20.563976, -65.826729, -19.945198]
---

# LMTPunutuma

Capa vectorial geonode:LMTPunutuma de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:LMTPunutuma`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_lmtpunutuma`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmtpunutuma)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 289
- **Extensión WGS84:** `[-66.694891, -20.563976, -65.826729, -19.945198]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtpunutuma/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lmtpunutuma) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmtpunutuma`).
[^metadata]: Metadatos de geonode:LMTPunutuma en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtpunutuma/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtpunutuma/datapackage.json`).
