---
type: "Dataset"
title: "Ext_soli_24"
description: "Capa vectorial geonode:Ext_soli_24 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_ext_soli_24"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_ext_soli_24)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ext_soli_24/metadata.json"
    title: "Metadatos de geonode:Ext_soli_24 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ext_soli_24/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ext_soli_24"
    alt_label:
      - "geonode:Ext_soli_24"
      - "geodatosbolivia_mhe_geoportal_geonode_ext_soli_24"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_ext_soli_24/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 426418
      sha256: "5c5829b1b6be9797a0c52acdfbbadf827d2df65dc35609d0a66008b38e2d2a92"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_ext_soli_24/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 998299
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_ext_soli_24/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 65974
      sha256: "345d4e6878b7133920ff0f4a26be0daf50cb676efe142ef6de584920c33793a5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ext_soli_24/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ext_soli_24/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ext_soli_24/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.46204, -18.974268, -63.495568, -10.828892]
---

# Ext_soli_24

Capa vectorial geonode:Ext_soli_24 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Ext_soli_24`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_ext_soli_24`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_ext_soli_24)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-69.46204, -18.974268, -63.495568, -10.828892]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ext_soli_24/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_ext_soli_24) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_ext_soli_24`).
[^metadata]: Metadatos de geonode:Ext_soli_24 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ext_soli_24/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ext_soli_24/datapackage.json`).
