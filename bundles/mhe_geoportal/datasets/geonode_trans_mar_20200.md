---
type: "Dataset"
title: "Trans_Mar_20200"
description: "Capa vectorial geonode:Trans_Mar_20200 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_trans_mar_20200"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_trans_mar_20200)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trans_mar_20200/metadata.json"
    title: "Metadatos de geonode:Trans_Mar_20200 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trans_mar_20200/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Trans_Mar_20200"
    alt_label:
      - "geonode:Trans_Mar_20200"
      - "geodatosbolivia_mhe_geoportal_geonode_trans_mar_20200"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_trans_mar_20200/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 355833
      sha256: "6fdcaf5ca4b65d03b5fe4419291fa964da5cd259d0679bad5542440b1f6f8318"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_trans_mar_20200/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 935458
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_trans_mar_20200/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 92516
      sha256: "7e3c2b74ea0e22e0e1c3c8983971c0348bf8c2d803b832931890bc0ca5fef0e3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trans_mar_20200/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trans_mar_20200/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trans_mar_20200/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.067686, -62.518619, -13.74719]
---

# Trans_Mar_20200

Capa vectorial geonode:Trans_Mar_20200 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Trans_Mar_20200`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_trans_mar_20200`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_trans_mar_20200)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 281
- **Extensión WGS84:** `[-69.034084, -22.067686, -62.518619, -13.74719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trans_mar_20200/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_trans_mar_20200) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_trans_mar_20200`).
[^metadata]: Metadatos de geonode:Trans_Mar_20200 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trans_mar_20200/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_trans_mar_20200/datapackage.json`).
