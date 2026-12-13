---
type: "Dataset"
title: "MV_Grid_Exten"
description: "Capa vectorial geonode:MV_Grid_Exten de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mv_grid_exten"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mv_grid_exten)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mv_grid_exten/metadata.json"
    title: "Metadatos de geonode:MV_Grid_Exten en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mv_grid_exten/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "MV_Grid_Exten"
    alt_label:
      - "geonode:MV_Grid_Exten"
      - "geodatosbolivia_mhe_geoportal_geonode_mv_grid_exten"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mv_grid_exten/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1766448
      sha256: "b8aab8e038a1e70a20544a1fdb7da1072082aa51bd0815b42e29e9b9050ff1d1"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mv_grid_exten/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5393194
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mv_grid_exten/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 406465
      sha256: "97d3ad6cea234fa458ef20f5520fd624ecd8b690353f9cf862c05a554a1d4462"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mv_grid_exten/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mv_grid_exten/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mv_grid_exten/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.598164, -22.851895, -57.72385, -10.424847]
---

# MV_Grid_Exten

Capa vectorial geonode:MV_Grid_Exten de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:MV_Grid_Exten`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_mv_grid_exten`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mv_grid_exten)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8767
- **Extensión WGS84:** `[-69.598164, -22.851895, -57.72385, -10.424847]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mv_grid_exten/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mv_grid_exten) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mv_grid_exten`).
[^metadata]: Metadatos de geonode:MV_Grid_Exten en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mv_grid_exten/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mv_grid_exten/datapackage.json`).
