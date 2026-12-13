---
type: "Dataset"
title: "ghi_ep_alto_lp_01"
description: "Capa vectorial geonode:ghi_ep_alto_lp_01 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_ghi_ep_alto_lp_01"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_ghi_ep_alto_lp_01)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ghi_ep_alto_lp_01/metadata.json"
    title: "Metadatos de geonode:ghi_ep_alto_lp_01 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ghi_ep_alto_lp_01/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-01T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ghi_ep_alto_lp_01"
    alt_label:
      - "geonode:ghi_ep_alto_lp_01"
      - "geodatosbolivia_mhe_geoportal_geonode_ghi_ep_alto_lp_01"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_ghi_ep_alto_lp_01/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5265731
      sha256: "1e8758309acaa59854166d7fab023cc03647a293a4decefdda67161178556470"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_ghi_ep_alto_lp_01/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17158886
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_ghi_ep_alto_lp_01/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2361179
      sha256: "10287aaaec124eaa39faef5c5838343089ec84c5ce6a39e77f8cb21bec936301"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ghi_ep_alto_lp_01/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ghi_ep_alto_lp_01/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ghi_ep_alto_lp_01/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.166552, -16.551869, -68.053451, -16.483235]
---

# ghi_ep_alto_lp_01

Capa vectorial geonode:ghi_ep_alto_lp_01 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ghi_ep_alto_lp_01`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_ghi_ep_alto_lp_01`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_ghi_ep_alto_lp_01)[^archive]
- **Fecha de archivado:** `2026-10-01`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36328
- **Extensión WGS84:** `[-68.166552, -16.551869, -68.053451, -16.483235]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ghi_ep_alto_lp_01/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_ghi_ep_alto_lp_01) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_ghi_ep_alto_lp_01`).
[^metadata]: Metadatos de geonode:ghi_ep_alto_lp_01 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ghi_ep_alto_lp_01/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_ghi_ep_alto_lp_01/datapackage.json`).
