---
type: "Dataset"
title: "LV_Grid_Exten0"
description: "Capa vectorial geonode:LV_Grid_Exten0 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lv_grid_exten0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lv_grid_exten0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lv_grid_exten0/metadata.json"
    title: "Metadatos de geonode:LV_Grid_Exten0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lv_grid_exten0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LV_Grid_Exten0"
    alt_label:
      - "geonode:LV_Grid_Exten0"
      - "geodatosbolivia_mhe_geoportal_geonode_lv_grid_exten0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lv_grid_exten0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8398582
      sha256: "50a32054027266470b74732c80e07d9459c094b2f5877fb5b1212a89a5a990ca"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lv_grid_exten0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 56963967
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lv_grid_exten0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2491176
      sha256: "87fb7ad9d08ae2247fc169e3a1a53b159e695f90aafd470e967aaf3c66e1ddb3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lv_grid_exten0/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lv_grid_exten0/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lv_grid_exten0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.59862, -22.850689, -57.728003, -10.422165]
---

# LV_Grid_Exten0

Capa vectorial geonode:LV_Grid_Exten0 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:LV_Grid_Exten0`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_lv_grid_exten0`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lv_grid_exten0)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 157501
- **Extensión WGS84:** `[-69.59862, -22.850689, -57.728003, -10.422165]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lv_grid_exten0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lv_grid_exten0) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lv_grid_exten0`).
[^metadata]: Metadatos de geonode:LV_Grid_Exten0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lv_grid_exten0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lv_grid_exten0/datapackage.json`).
