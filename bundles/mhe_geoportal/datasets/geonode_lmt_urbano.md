---
type: "Dataset"
title: "LMT_Urbano"
description: "Capa vectorial geonode:LMT_Urbano de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmt_urbano"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lmt_urbano)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_urbano/metadata.json"
    title: "Metadatos de geonode:LMT_Urbano en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_urbano/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LMT_Urbano"
    alt_label:
      - "geonode:LMT_Urbano"
      - "geodatosbolivia_mhe_geoportal_geonode_lmt_urbano"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmt_urbano/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 135323
      sha256: "1017f00ec835bf19b77998c6b2bc5e3925a5e74ef78cad2e23af55c064948d2d"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmt_urbano/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 630045
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmt_urbano/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 122435
      sha256: "d5e762630e1ed613771030ec01da5b2fa663ba6d553cca7d52d205d65bc76eab"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_urbano/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_urbano/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_urbano/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.901142, -19.870693, -65.654137, -19.42656]
---

# LMT_Urbano

Capa vectorial geonode:LMT_Urbano de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:LMT_Urbano`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_lmt_urbano`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmt_urbano)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1739
- **Extensión WGS84:** `[-65.901142, -19.870693, -65.654137, -19.42656]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_urbano/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lmt_urbano) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmt_urbano`).
[^metadata]: Metadatos de geonode:LMT_Urbano en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_urbano/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmt_urbano/datapackage.json`).
